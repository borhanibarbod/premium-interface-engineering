#!/usr/bin/env python3
"""Sample CSS cubic-bezier curves by inverting monotone x(u) via bisection.
For comparing motion tokens; not a runtime animation engine."""
import argparse, json, math

def component(u, a, b):
    return 3*(1-u)**2*u*a + 3*(1-u)*u*u*b + u**3

def ease(x, points):
    if len(points) != 4 or not all(math.isfinite(a) for a in points):
        raise ValueError("four finite control coordinates required")
    x1, y1, x2, y2 = points
    if not 0 <= x1 <= 1 or not 0 <= x2 <= 1:
        raise ValueError("x coordinates must be in [0,1]")
    if math.isnan(x):
        raise ValueError("time must not be NaN")
    if x <= 0 or x >= 1:
        return min(1.0, max(0.0, x))
    lo, hi = 0.0, 1.0
    for _ in range(52):
        mid=(lo+hi)/2
        if component(mid,x1,x2) < x:
            lo=mid
        else:
            hi=mid
    return component((lo+hi)/2,y1,y2)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("points",nargs=4,type=float)
    p.add_argument("--duration",type=float,default=260,help="milliseconds")
    p.add_argument("--steps",type=int,default=10)
    a=p.parse_args()
    if not math.isfinite(a.duration) or a.duration <= 0 or not 2 <= a.steps <= 1000:
        p.error("duration must be positive and steps in [2,1000]")
    try:
        rows=[{"time_ms":round(i/a.steps*a.duration,3),
               "progress_percent":round(100*ease(i/a.steps,a.points),4)} for i in range(a.steps+1)]
        print(json.dumps(rows,indent=2))
    except ValueError as e:
        p.error(str(e))

if __name__=="__main__":
    main()
