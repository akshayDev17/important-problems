// Codeforces 1418C - Mortal Kombat Tower (run-length greedy)
// Input: t test cases; each has n, then n integers a_i (0 = easy, 1 = hard).
// The friend must clear boss 0, so pay a[0]. After that, every maximal run of
// L hard bosses in a[1..n-1] costs floor(L/3): start the run on my session,
// then repeat "me 2, friend 1 (pays)".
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

        long long points = a[0];
        int runLength = 0;
        for (int i = 1; i < n; i++) {
            if (a[i] == 1) {
                runLength++;
            } else {
                points += runLength / 3;
                runLength = 0;
            }
        }
        points += runLength / 3;
        cout << points << '\n';
    }
    return 0;
}
