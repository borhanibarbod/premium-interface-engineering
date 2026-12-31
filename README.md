# Premium Interface Engineering

An AI agent skill for evidence-driven UI/UX design, frontend engineering, motion design and rigorous design auditing.

The workflow evaluates alternatives before implementation, preserves the existing application architecture, and checks the resulting interface against functional, accessibility, performance and maintenance requirements. It is designed to help agents make defensible design decisions rather than apply a fixed aesthetic or component library.

## What is included

- **Decision protocol:** compare distinct design directions, apply hard eligibility gates, score evidence and challenge the leading option.
- **Visual and motion guidance:** composition, typography, responsive states, animation timing, interruption and reduced motion.
- **Reference catalog:** design systems, component and animation libraries, platform adapters and source provenance.
- **Python tools:** deterministic scoring, cubic-bezier sampling and heuristic animation scanning.
- **Verification:** pre-implementation and post-implementation review of real interfaces.

## Getting started

Clone the repository and enter its root:
```bash
git clone https://github.com/borhanibarbod/premium-interface-engineering.git
cd premium-interface-engineering
```

For a reproducible, versioned installation, use the [v1.0.0 release](https://github.com/borhanibarbod/premium-interface-engineering/releases/tag/v1.0.0) and extract the source archive.

Install the repository as a skill in a compatible agent environment (the skill root is the directory containing `SKILL.md`). For an agent without skill installation support, provide `SKILL.md` and its referenced files as project context. The `agents/openai.yaml` configuration is optional host metadata; supported installation paths and capabilities depend on the host.

Example prompt:
> Use premium-interface-engineering to audit the current dashboard. Compare viable directions, preserve the existing stack, implement only justified improvements, and verify keyboard navigation, responsive layouts and reduced motion.

## Workflow

1. Inspect the product, constraints and baseline.
2. Compare candidates using evidence and hard gates.
3. Challenge the leading option and choose a reversible plan.
4. Implement with the existing stack where practical.
5. Verify the actual UI, document results and revise when needed.

## Command-line tools

The Python tools require Python 3.10+ and use only the standard library. From the repository root:

```bash
python scripts/rank_directions.py examples/decision.json
python scripts/curve_probe.py 0.2 0.8 0.2 1 --duration 260 --steps 10
python scripts/scan_motion.py /path/to/frontend
python -m unittest discover -s tests -v
```

The example decision is illustrative, not a measured benchmark. In the example, the native controls have a complete score of 100; the alternative is provisional because its compatibility gate and performance rating are unknown. Its score interval is 60–100, so the tool reports unresolved uncertainty rather than declaring strict dominance. The ranking tool compares supplied scores and gates; it cannot determine whether evidence is true. The motion scanner is heuristic and does not replace runtime accessibility or performance testing.

## Repository guide

| Path | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | Main skill instructions |
| [references/decision-engine.md](references/decision-engine.md) | Candidate evaluation and uncertainty |
| [references/library-catalog.md](references/library-catalog.md) | Optional libraries and selection criteria |
| [references/advanced-design-sources.md](references/advanced-design-sources.md) | Additional design references |
| [references/verification.md](references/verification.md) | Audit and acceptance checks |
| [references/sources.md](references/sources.md) | Source provenance and attribution |
| [assets/](assets/) | Original motion tokens and icon |
| [scripts/](scripts/) | Standalone Python utilities |

## License

Original project code and documentation are available under the [MIT License](LICENSE). Referenced third-party projects retain their own licenses. The conceptual adaptation of Unslop is attributed in [third-party notices](THIRD_PARTY_NOTICES.md). No upstream library code or restricted assets are bundled.
