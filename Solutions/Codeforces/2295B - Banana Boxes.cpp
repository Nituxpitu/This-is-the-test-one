// Problem: 2295B - Banana Boxes
// Link: https://codeforces.com/problemset/problem/2295/B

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
