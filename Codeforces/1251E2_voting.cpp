// Codeforces 1251E2 - Voting (Hard Version)
// Input (as I recall it): t test cases; each has n, then n lines "m_i p_i".
// Sweep thresholds k = n-1 .. 0, pool = unbought voters with m >= k (min-heap on price),
// buy the cheapest while cnt(m<k) + bought < k.
#include <functional>
#include <iostream>
#include <queue>
#include <vector>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    cin >> t;
    while (t--) {
        int n;
        cin >> n;
        vector<vector<int>> pricesByM(n);
        for (int i = 0; i < n; i++) {
            int m, p;
            cin >> m >> p;
            pricesByM[m].push_back(p);
        }

        priority_queue<int, vector<int>, greater<int>> pool;
        long long cost = 0;
        int bought = 0, added = 0;
        for (int k = n - 1; k >= 0; k--) {
            for (int p : pricesByM[k]) pool.push(p);
            added += pricesByM[k].size();
            int below = n - added;  // cnt(m < k)
            while (below + bought < k) {
                cost += pool.top();
                pool.pop();
                bought++;
            }
        }
        cout << cost << '\n';
    }
    return 0;
}
