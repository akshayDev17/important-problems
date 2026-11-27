// Codeforces 1037D - Valid BFS?
// Input: n, then n-1 edges "x y" of a tree, then the sequence a_1..a_n to check.
// The children of a[i] must be exactly the next block a[j..j+count-1], where count is
// the number of a[i]'s neighbours not yet printed. Once a child is confirmed, its parent
// is erased from the child's set, so that set's size is the child's own child count later.
#include <iostream>
#include <set>
#include <vector>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    vector<set<int>> adjSet(n + 1);
    for (int e = 0; e < n - 1; e++) {
        int x, y;
        cin >> x >> y;
        adjSet[x].insert(y);
        adjSet[y].insert(x);
    }
    vector<int> bfsTraversed(n);
    for (int &v : bfsTraversed) cin >> v;

    if (bfsTraversed[0] != 1) {
        cout << "No\n";
        return 0;
    }

    int i = 0, j = 1;
    while (i < n && j < n) {
        int parent = bfsTraversed[i];
        int count = adjSet[parent].size();
        while (count > 0) {
            int child = bfsTraversed[j];
            if (adjSet[parent].count(child) == 0) {
                cout << "No\n";
                return 0;
            }
            adjSet[child].erase(parent);
            j++;
            count--;
        }
        i++;
    }
    cout << "Yes\n";
    return 0;
}
