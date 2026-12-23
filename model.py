"""Exact portfolio enumeration for a small synthetic infrastructure program."""
from dataclasses import dataclass
from itertools import combinations
import argparse

@dataclass(frozen=True)
class Project:
    name: str
    cost: int  # thousands of dollars
    benefits: tuple[int, ...]

PROJECTS = (
    Project("A: culvert renewal", 420, (34,55,28,41)),
    Project("B: bridge repair", 700, (65,38,80,49)),
    Project("C: pump redundancy", 300, (22,41,35,30)),
    Project("D: slope stabilization", 560, (28,71,30,58)),
    Project("E: drainage", 260, (27,35,22,29)),
    Project("F: inspection upgrades", 180, (16,14,23,20)),
    Project("G: road rehabilitation", 650, (58,24,49,41)),
    Project("H: emergency access", 390, (24,38,45,56)),
)

def optimize(projects, budget, objective="worst", max_projects=None):
    if budget < 0 or objective not in ("worst", "mean") or (max_projects is not None and max_projects < 0):
        raise ValueError("Invalid budget, objective, or portfolio limit")
    if not projects or not projects[0].benefits:
        raise ValueError("At least one project and scenario required")
    n=len(projects[0].benefits)
    if any(p.cost<0 or len(p.benefits)!=n for p in projects):
        raise ValueError("Inconsistent costs or scenarios")
    best = None
    for k in range(min(len(projects),max_projects if max_projects is not None else len(projects))+1):
        for subset in combinations(projects,k):
            cost=sum(p.cost for p in subset)
            if cost>budget: continue
            totals=tuple(sum(p.benefits[i] for p in subset) for i in range(n))
            worst,mean=min(totals),sum(totals)/n
            score=worst if objective=="worst" else mean
            key=(score,-cost)
            if best is None or key>best[0]:
                best=(key,dict(projects=tuple(p.name for p in subset),cost=cost,totals=totals,worst=worst,mean=mean))
    return best[1]

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--budgets",type=int,nargs="+",default=[750,1000,1250,1500,2000])
    parser.add_argument("--max-projects",type=int,default=4)
    args=parser.parse_args()
    print("Budget ($k) | Objective | Cost ($k) | Worst | Mean | Portfolio")
    for b in args.budgets:
        for objective in ("worst","mean"):
            p=optimize(PROJECTS,b,objective,args.max_projects)
            print(f"{b:11} | {objective:9} | {p['cost']:9} | {p['worst']:5} | {p['mean']:5.1f} | "+", ".join(p["projects"]))

if __name__=="__main__": main()
