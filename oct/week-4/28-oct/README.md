# Day 28 · 28-oct (Wed)

**Topic** — Binary search on condition (parametric search)

**DON'T REACH FOR** — `bisect`. Build the 'can we do it in X?' feasibility check.

## Problems & Solutions

### Problem 1 · Capacity to Ship Packages Within D Days

- **Solution File** — [problem_1_capacity_to_ship_packages_within_d_days.py](./problem_1_capacity_to_ship_packages_within_d_days.py)
- **Approach** — Binary-search capacities from the heaviest package to the total weight.
  For each capacity, load packages in order and start a new day only when the next package would exceed capacity. If the shipment fits within the deadline, keep the midpoint as the upper bound.
- **Time Complexity** — `O(N log(R + 1))`, where `N` is the number of packages and `R = sum(weights) - max(weights) + 1` is the number of candidate capacities.
- **Space Complexity** — `O(1)` auxiliary space.
- **Edge Case Missed on First Attempt** — A package that brings the load exactly to capacity still fits that day. The submitted code handles this with a strict `>` check.

### Problem 2 · Koko Eating Bananas

Pending submission.

### Problem 3 · Allocate Minimum Pages (GFG)

Pending submission.

## Discord Submission Command

Replace the two placeholders once the remaining solutions are pushed.

```text
/done day28 https://github.com/gameway-sn/DSA_ALPHA_300/blob/main/oct/week-4/28-oct/problem_1_capacity_to_ship_packages_within_d_days.py <link_to_prob_2> <link_to_prob_3>
```
