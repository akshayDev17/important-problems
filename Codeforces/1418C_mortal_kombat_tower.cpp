// Codeforces 1418C - Mortal Kombat Tower
// Input: t test cases; each has n, then n integers a_i (0 = easy, 1 = hard).
// fromHere[i][turn] = min skip points to clear bosses i..n-1 when `turn` starts a session
// (turn 0 = friend, 1 = me). A session clears 1 or 2 bosses, then the turn flips.
#include <algorithm>
#include <array>
#include <iostream>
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
        vector<int> a(n);
        for (int &x : a) cin >> x;

        const int INF = 1e9;
        const int FRIEND = 0, ME = 1;
        vector<array<int, 2>> fromHere(n + 2, {0, 0});
        for (int i = n - 1; i >= 0; i--) {
            int friendOne = a[i] + fromHere[i + 1][ME];
            int friendTwo = (i + 1 < n) ? a[i] + a[i + 1] + fromHere[i + 2][ME] : INF;
            fromHere[i][FRIEND] = min(friendOne, friendTwo);

            int meOne = fromHere[i + 1][FRIEND];
            int meTwo = (i + 1 < n) ? fromHere[i + 2][FRIEND] : INF;
            fromHere[i][ME] = min(meOne, meTwo);
        }
        cout << fromHere[0][FRIEND] << '\n';
    }
    return 0;
}
