# Infrastructure portfolio optimization

A small exact decision-analysis model for selecting infrastructure projects under a budget and uncertain benefits. The eight projects, costs and outcome scores are invented for demonstration.

## Decision model

Select binary variables x_i to maximize either:
- Mean scenario benefit (equal scenario weights, illustrative rather than estimated probabilities).
- Minimum scenario benefit (maximin robustness).

Subject to total capital cost ≤ budget, and an optional maximum project count. Benefits are additive across selected projects within each of four synthetic scenarios; scores are dimensionless decision units.

The solver enumerates all feasible subsets, so the reported solution is exact for this small case. Ties prefer lower cost, then the first subset in enumeration order.

## Run

Python 3.10+; no external dependencies.

```sh
python model.py
python model.py --budgets 900 1200 1600 --max-projects 5
python -m unittest -v
```

The sensitivity output reports selected projects, total cost in thousands of dollars, worst-case and mean scores across budgets and objectives.

## Interpretation

A portfolio that maximizes average benefit can sacrifice performance in an adverse scenario. Maximin gives a conservative alternative. The budget sweep indicates where additional capital creates meaningful improvements and where the project-count constraint limits options.

## Example results

At a $1.5M budget and four-project cap, the maximin portfolio costs $1.44M and achieves a worst-case score of 128 and average score of 136.5. The mean-optimal portfolio costs $1.37M, achieves an average score of 140.5, but lowers the worst-case score to 107. The two methods make the robustness trade-off transparent.

## Limitations

Not a real capital plan. Scores are synthetic and additive; project interdependencies, discounting, maintenance costs and equity are omitted. Enumeration grows exponentially; a larger problem should use a mixed-integer optimization solver and validate benefit assumptions.
