# Week 2 - Solutions with explanations
- day6_collections.py: lists keep order; a set removes repeats; a dictionary counts letters.
- utils.py: reusable functions. A palindrome equals its reverse; vowels are counted one by one; second largest uses sorted unique values.
- day8_problems.py: uses utils.py on your input.

## Debugging (day9_broken.py -> day9_fixed.py)
1. The loop started at 1 and skipped the first mark.
2. `total = marks[i]` replaced the total instead of adding (`+=`).
3. An empty list would divide by zero, so it now returns 0.
Before: Average: 26.67. After: Average: 70.0
