// Codeforces 1203F2
// Input: n r, then n lines "a_i b_i".
#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, r;
    cin >> n >> r;
    vector<pair<int, int>> up, down;
    for (int i = 0; i < n; i++) {
        int a, b;
        cin >> a >> b;
        (b >= 0 ? up : down).push_back({a, b});
    }

    sort(up.begin(), up.end());
    int count = 0;
    for (auto [a, b] : up) {
        if (r >= a) {
            r += b;
            count++;
        }
    }

    sort(down.begin(), down.end(), [](const pair<int, int> &x, const pair<int, int> &y) {
        return x.first + x.second > y.first + y.second;
    });
    int m = down.size();
    vector<int> best(m + 1, -1);
    best[0] = r;
    for (auto [a, b] : down) {
        for (int c = m - 1; c >= 0; c--) {
            if (best[c] >= a && best[c] + b >= 0) best[c + 1] = max(best[c + 1], best[c] + b);
        }
    }
    int extra = 0;
    for (int c = 0; c <= m; c++) {
        if (best[c] >= 0) extra = c;
    }
    cout << count + extra << '\n';
    return 0;
}
