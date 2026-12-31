#!/usr/bin/env python3
"""Validate and compare design decision records; never certify taste or release."""
import argparse
import json
import math
from pathlib import Path

def compare(record):
    weights = record.get("weights")
    gates = record.get("required_gates")
    candidates = record.get("candidates")
    if not isinstance(weights, dict) or not weights or any(
        type(w) not in (int,float) or not math.isfinite(w) or w <= 0
        for w in weights.values()
    ) or not math.isclose(sum(weights.values()), 100, abs_tol=1e-8):
        raise ValueError("weights must be finite positive numbers totaling 100")
    if not isinstance(gates, list) or not gates or any(not isinstance(g,str) or not g.strip() for g in gates) or len(set(gates)) != len(gates):
        raise ValueError("required_gates must name distinct applicable gates")
    if not isinstance(candidates, list) or not candidates:
        raise ValueError("candidates must be a nonempty list")
    rows, names = [], set()
    for c in candidates:
        name = c.get("name")
        if not isinstance(name,str) or not name.strip() or name in names:
            raise ValueError("candidate names must be nonempty and unique")
        names.add(name)
        states, scores = c.get("gates"), c.get("scores")
        if not isinstance(states,dict) or set(states) != set(gates):
            raise ValueError(f"{name}: all required gates must be rated, no extras")
        if not isinstance(scores,dict) or set(scores) != set(weights):
            raise ValueError(f"{name}: all scoring axes must be rated, no extras")
        if any(s not in ("pass","fail","unknown") for s in states.values()):
            raise ValueError(f"{name}: required gates accept pass/fail/unknown only")
        if any(s is not None and (type(s) not in (int,float) or s not in (0,1,2)) for s in scores.values()):
            raise ValueError(f"{name}: scores must be 0, 1, 2 or null")
        failed = [g for g in gates if states[g] == "fail"]
        unknown = [g for g in gates if states[g] == "unknown"]
        low = sum(weights[k]*v/2 for k,v in scores.items() if v is not None)
        high = low + sum(weights[k] for k,v in scores.items() if v is None)
        rows.append({"name":name,"status":"rejected" if failed else "provisional" if unknown else "eligible",
                     "failed_gates":failed,"unknown_gates":unknown,"unknown_axes":[k for k,v in scores.items() if v is None],
                     "lower":round(low,6),"upper":round(high,6)})
    eligible = sorted((r for r in rows if r["status"]=="eligible"),key=lambda r:(-r["lower"],-r["upper"],r["name"]))
    possible = [r for r in rows if r["status"]!="rejected"]
    leader = eligible[0] if eligible else None
    # Strict dominance includes provisional competitors; any overlap is unresolved.
    dominates = leader is not None and not leader["unknown_axes"] and all(
        leader["lower"] > r["upper"] for r in possible if r is not leader)
    return {"candidates":rows, "eligible_order":[r["name"] for r in eligible],
            "numeric_leader":leader["name"] if leader else None,
            "strict_numeric_dominance":dominates,
            "decision_status":"review_supported_leader" if dominates else "resolve_uncertainty_or_tradeoff",
            "note":"Numerical comparison only. Verify evidence, sensitivity, scope and actual UI. No release approval."}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("record",type=Path)
    a=p.parse_args()
    try:
        result=compare(json.loads(a.record.read_text(encoding="utf-8")))
    except (OSError,ValueError,TypeError,AttributeError) as exc:
        p.error(str(exc))
    print(json.dumps(result,indent=2,ensure_ascii=False))

if __name__ == "__main__":
    main()
