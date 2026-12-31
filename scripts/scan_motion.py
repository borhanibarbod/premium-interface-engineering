#!/usr/bin/env python3
"""Advisory static scan. Not an accessibility or performance verdict."""
import argparse
import json
import os
import re
from pathlib import Path

RULES = {
    "transition-all": (r"(?:\btransition-all\b|\btransition\s*:\s*['\"]?all\b)", "Specify the properties that should animate."),
    "geometry-transition": (r"\btransition(?:-property)?\s*:\s*[^;\n]*\b(?:width|height|top|left|margin|padding)\b", "Check actual layout impact; consider transform/projection."),
    "infinite-animation": (r"\b(?:animate-(?:spin|pulse|bounce|ping)|animation-iteration-count\s*:\s*infinite|repeat\s*:\s*Infinity)\b", "Confirm actual purpose, reduced-motion and visibility handling."),
    "paint-effect": (r"\b(?:backdrop-filter|backdrop-blur|feDisplacementMap|filter\s*:\s*blur)\b", "Inspect repaint/compositing cost and read contrast."),
    "global-will-change": (r"\bwill-change\s*:\s*(?:transform|opacity|filter|all)\b", "Scope promotion to active interactions, avoid idle layers."),
    "manual-loop": (r"\b(?:requestAnimationFrame|setInterval)\s*\(", "Review unmount cancellation, hidden/offscreen handling and update rate."),
    "animation-gates-state": (r"\b(?:onAnimationComplete|onExitComplete|onTransitionEnd)\b", "Ensure business state and input handling are not delayed by visuals."),
    "legacy-motion-import": (r"\bfrom\s*['\"]framer-motion['\"]", "Check existing installed version; don't introduce duplicate motion runtime."),
}
COMPILED = {key: (re.compile(pattern, re.I), advice) for key, (pattern, advice) in RULES.items()}
EXTENSIONS = {".css", ".scss", ".sass", ".less", ".tsx", ".jsx", ".ts", ".js", ".mjs", ".vue", ".svelte", ".html", ".qml"}
SKIP = {"node_modules", ".git", "dist", "build", ".next", ".nuxt", ".cache", "coverage", "vendor", ".venv", "__pycache__"}

def scan(root: Path):
    findings = []
    files = 0
    for folder, dirs, names in os.walk(root, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d not in SKIP and not (Path(folder)/d).is_symlink())
        for name in sorted(names):
            path = Path(folder)/name
            if path.suffix.lower() not in EXTENSIONS or path.is_symlink():
                continue
            try:
                if path.stat().st_size > 1_000_000:
                    continue
                lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
            except OSError:
                continue
            files += 1
            for number, line in enumerate(lines, 1):
                for rule, (pattern, advice) in COMPILED.items():
                    if pattern.search(line):
                        findings.append({"file": path.relative_to(root).as_posix(),
                                         "line": number, "rule": rule, "advice": advice,
                                         "excerpt": line.strip()[:180]})
    return {"files_scanned": files, "findings": findings,
            "note": "Heuristic only: manually review results and run interactive/browser tests."}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    root = args.root.resolve()
    if not root.is_dir():
        parser.error("root must be a project directory")
    print(json.dumps(scan(root), indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
