// Codeforces 545C - Woodcutters
// Input: n, then n lines "x_i h_i" with x strictly increasing.
// f[i][prev] = max trees felled among i..n-1, given how tree i-1 was handled
// (prev = PREV_LEFT, PREV_STAYS or PREV_RIGHT). Only PREV_RIGHT shrinks tree i's left space.
#include <algorithm>
#include <array>
#include <iostream>
#include <vector>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    vector<long long> x(n), h(n);
    for (int i = 0; i < n; i++) cin >> x[i] >> h[i];

    if (n == 1) {
        cout << 1 << '\n';
        return 0;
    }

    const int PREV_LEFT = 0, PREV_STAYS = 1, PREV_RIGHT = 2;
    vector<array<int, 3>> f(n, {0, 0, 0});
    f[n - 1] = {1, 1, 1};  // the last tree can always fall right

    for (int i = n - 2; i >= 1; i--) {
        long long rightSpace = x[i + 1] - x[i];
        int stays = f[i + 1][PREV_STAYS];
        int fellRight = (h[i] >= rightSpace) ? 0 : 1 + f[i + 1][PREV_RIGHT];

        for (int prev : {PREV_LEFT, PREV_STAYS, PREV_RIGHT}) {
            long long leftSpace = x[i] - x[i - 1] - (prev == PREV_RIGHT ? h[i - 1] : 0);
            int fellLeft = (h[i] >= leftSpace) ? 0 : 1 + f[i + 1][PREV_LEFT];
            f[i][prev] = max({fellLeft, stays, fellRight});
        }
    }

    // the first tree has open space on its left, so it falls left
    cout << 1 + f[1][PREV_LEFT] << '\n';
    return 0;
}
