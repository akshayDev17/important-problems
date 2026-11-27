# Graphs

Code: [shortestPaths.cpp](shortestPaths.cpp) ([tests](shortestPathTests.txt)), [mst.cpp](mst.cpp) ([tests](mstTests.txt)), [dfs_stack.cpp](dfs_stack.cpp).

## Contents
1. [DFS using stack(iterative DFS)](#iterative_dfs)
1. [Bellman Ford Algorithm](#bellman_ford)
1. [Dijsktra's Algorithm](#dijkstra)

## DFS using stack(iterative DFS)<a name="iterative_dfs"></a>

## Bellman Ford Algorithm<a name="bellman_ford"></a>
1. Single Source Shortest path to all nodes.
2. Initialize Adjacency list: (node,edgeWeight)
3. Initialize dist array with all values as INT_MAX
4. Check if negative edge cycle exists:
    1. dist[start] = 0
    2. For `|V|-1` times, iterate through all edges `E` of the graph, updating `dist[v]` to `dist[u]+edgeLen` for each edge if `dist[v]` was larger. \
       For each edge, this operation is known as *relaxing an edge*.
    3. Again relax all edges once to see if any `dist[u]` gets updated, if yes, then there is a negative edge cycle.
5. If not:
    1. `dist` contains the shortest distance for each node from starting node.
6. Hence, **for Bellman Ford** , we require an **edge-representation of a graph**.
7. mnemonic to not confuse with Dijkstra:
    - Bellman ford is able to handle negative edges and can be used for negative-cycle detection, hence will have to have bound no. of iterations.
    - then think of how far in terms of no. of edges can a vertex be from another in a graph of V vertices.

## Dijsktra's Algorithm<a name="dijkstra"></a>
1. Single Source Shortest path to all nodes.
2. Initialize Adjacency list: (node,edgeWeight)
3. Initialize dist array with all values as INT_MAX
4. Initialize a priority queue(as a min heap), push (0, start) because distance of start from start is 0.
5. Iterate while the priority queue is not empty:
    1. Pop the top = (distVal, node).
    2. `if dist[node] <= distVal`
        1. `dist[node] = distVal`
        2. Iterate through all nodes in the adjacency list of node, `adjNode`:
            1. If `dist[adjNode] > dist[node]+adjNodeEdgeVal`, make `dist[adjNode] = dist[node]+adjNodeEdgeVal` and
            2. push `(dist[adjNode], adjNode)` to the priority queue.
6. We can easily see that if we have a negative edge weight cycle, i.e. a cycle with the sum of all edge weights being negative, then we will always iterate through the nodes of this cycle, updating the `dist[]` to a smaller value , and hence the update will become an infinite loop.
7. Hence we first need to check/be sure that the input graph doesn't have a negative cycle.
8. Time Complexity = O((V+E)logV) , Memory: O(V+E)
