// Codeforces 1076D - Edge Deletion
// Input: n m k, then m lines "x y w" (edges numbered 1..m in input order).
// 1. Dijkstra from 1; parentEdge[v] = index of the edge that last relaxed v.
//    Those n-1 edges form a shortest-path tree.
// 2. BFS over that tree from 1, collecting tree edges level by level.
//    The first min(k, n-1) of them form a connected subtree containing 1,
//    so every kept edge makes one more vertex good.
#include <algorithm>
#include <climits>
#include <iostream>
#include <queue>
#include <vector>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m, k;
    cin >> n >> m >> k;
    vector<long long> weight(m + 1);
    vector<vector<pair<int, int>>> adj(n + 1);  // (neighbour, edge index)
    for (int e = 1; e <= m; e++) {
        int x, y;
        cin >> x >> y >> weight[e];
        adj[x].push_back({y, e});
        adj[y].push_back({x, e});
    }

    vector<long long> d(n + 1, LLONG_MAX);
    vector<int> parentEdge(n + 1, 0), parentVertex(n + 1, 0);
    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<>> minHeap;
    d[1] = 0;
    minHeap.push({0, 1});
    while (!minHeap.empty()) {
        auto [dist, top] = minHeap.top();
        minHeap.pop();
        if (dist > d[top]) continue;  // stale entry
        for (auto [v, e] : adj[top]) {
            if (d[v] > d[top] + weight[e]) {
                d[v] = d[top] + weight[e];
                parentEdge[v] = e;
                parentVertex[v] = top;
                minHeap.push({d[v], v});
            }
        }
    }

    vector<vector<pair<int, int>>> treeChildren(n + 1);  // (child, edge index)
    for (int v = 2; v <= n; v++) treeChildren[parentVertex[v]].push_back({v, parentEdge[v]});

    vector<int> kept;
    int limit = min(k, n - 1);
    queue<int> bfs;
    bfs.push(1);
    while (!bfs.empty() && (int)kept.size() < limit) {
        int u = bfs.front();
        bfs.pop();
        for (auto [v, e] : treeChildren[u]) {
            if ((int)kept.size() == limit) break;
            kept.push_back(e);
            bfs.push(v);
        }
    }

    cout << kept.size() << '\n';
    for (int e : kept) cout << e << ' ';
    cout << '\n';
    return 0;
}
