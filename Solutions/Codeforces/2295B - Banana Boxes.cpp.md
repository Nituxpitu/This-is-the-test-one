# 2295B - Banana Boxes

**Platform:** Codeforces | **Topics:** Implementation, Math, Sorting
**Problem Link:** https://codeforces.com/problemset/problem/2295/B

> Notes written by AI from your accepted solution.

---

## 1. Your Solution

- **Approach:** Sort by value descending and sum index jumps
- **Time Complexity:** `O(n log n)`
- **Space Complexity:** `O(n)`
- **Summary:** The code reads n values with their original indices, sorts them in descending order of value, then outputs the first index plus the sum of absolute differences between consecutive indices in that sorted order.

```cpp
#include <bits/stdc++.h>

using namespace std;

void solve() {
    int n;
    cin >> n;
    vector<pair<int, int>> a(n);
    for (int i = 0; i < n; ++i) {
        cin >> a[i].first;
        a[i].second = i;
    }
    sort(a.rbegin(), a.rend());
    long long an = a[0].second;
    for (int i = 1; i < n; ++i) {
        an += abs(a[i].second - a[i - 1].second);
    }
    cout << an << '\n';
}

signed main() {
    signed t_ = 1;
    cin >> t_;
    while (t_--) {
        solve();
    }
}
```

---

## 2. How You Thought About It

_Reconstructed by the AI from your code._

1. The problem requires computing a total based on processing boxes in decreasing order of banana count.
2. Store each box's value together with its original position so the position can be tracked after sorting.
3. Sort the pairs by value in descending order to determine the processing sequence.
4. Start from the position of the largest box and add the distance moved between each consecutive box in that order.
5. Output the accumulated total for each test case.

---

## 3. Key Revision Takeaways

- Pair each value with its original index before sorting to preserve position information.
- Sorting descending by value gives the required processing order.
- Use long long for the accumulated answer to avoid overflow on large index sums.
