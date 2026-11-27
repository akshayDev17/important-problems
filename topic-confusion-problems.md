# Codeforces problems that disguise their topic

Each problem below hides which topic it belongs to, and several topics look like a reasonable fit.
For each one, the confusion is backed by two kinds of evidence:

- **Official evidence.** The Codeforces tags list several topics, or the easy and hard versions are tagged differently. Tags, ratings and solve counts come from the Codeforces API (fetched 2026-11-25).
- **Executable evidence.** [topic_confusion_verify.py](topic_confusion_verify.py) runs every intended solution below against a brute-force solver on 3,000 random small inputs, and they agree on every input. For the six problems with an obvious wrong approach (Potions, Voting, Mortal Kombat Tower, Complete the Projects, Woodcutters, Chemical table), the script also shows that approach failing. The counterexamples quoted below are the smallest ones I found by searching, and each is small enough to check by hand. Run it with `python3 topic_confusion_verify.py`.

> The statements are summarised from memory, because Codeforces blocks automated page fetches. The proofs hold for the statements as summarised here. Outside confirmation: every solution in the "Solution" column of the full table (in [Codeforces/](Codeforces/)) was **accepted** by the Codeforces judge, and the Potions solution matches two independent public solutions.

| # | Problem |
|---|---|
| 1 | [1037D Valid BFS?](https://codeforces.com/problemset/problem/1037/D) |
| 2 | [1012B Chemical table](https://codeforces.com/problemset/problem/1012/B) |
| 3 | [545C Woodcutters](https://codeforces.com/problemset/problem/545/C) |
| 4 | [1106D Lunar New Year and a Wander](https://codeforces.com/problemset/problem/1106/D) |
| 5 | [371D Vessels](https://codeforces.com/problemset/problem/371/D) |
| 6 | [1418C Mortal Kombat Tower](https://codeforces.com/problemset/problem/1418/C) |
| 7 | [1076D Edge Deletion](https://codeforces.com/problemset/problem/1076/D) |
| 8 | [1594D The Number of Imposters](https://codeforces.com/problemset/problem/1594/D) |
| 9 | [1242B 0-1 MST](https://codeforces.com/problemset/problem/1242/B) |
| 10 | [1144F Graph Without Long Directed Paths](https://codeforces.com/problemset/problem/1144/F) |
| 11 | [109C Lucky Tree](https://codeforces.com/problemset/problem/109/C) |
| 12 | [1526C2 Potions](https://codeforces.com/problemset/problem/1526/C2) |
| 13 | [1324F Maximum White Subtree](https://codeforces.com/problemset/problem/1324/F) |
| 14 | [1213G Path Queries](https://codeforces.com/problemset/problem/1213/G) |
| 15 | [1029E Tree with Small Distances](https://codeforces.com/problemset/problem/1029/E) |
| 16 | [1251E2 Voting](https://codeforces.com/problemset/problem/1251/E2) |
| 17 | [1336A Linova and Kingdom](https://codeforces.com/problemset/problem/1336/A) |
| 18 | [1520G To Go Or Not To Go?](https://codeforces.com/problemset/problem/1520/G) |
| 19 | [1203F2 Complete the Projects](https://codeforces.com/problemset/problem/1203/F2) |
| 20 | [1176E Cover it!](https://codeforces.com/problemset/problem/1176/E) |

<details>
<summary>Full table (spoilers: what each problem actually is)</summary>

Tags come from the Codeforces API (fetched 2026-11-26). The "Write-up" column says whether the problem has a section below and is covered by the verification script; for the ones marked "not yet", the "Actually" column is my claim and hasn't been checked against a brute force.

| # | Problem | Rating | Official tags | Looks like | Actually | Write-up | Solution |
|---|---|---|---|---|---|---|---|
| 1 | [1037D Valid BFS?](https://codeforces.com/problemset/problem/1037/D) | 1700 | dfs, graphs, shortest paths, trees | trying BFS orders / backtracking | sort each adjacency list by position in the given order, run one BFS, compare | not yet | [1037D_valid_bfs](Codeforces/1037D_valid_bfs.cpp) |
| 2 | [1012B Chemical table](https://codeforces.com/problemset/problem/1012/B) | 1900 | constructive algorithms, dfs, dsu, graphs, matrices | matrix / counting | connected components (DSU) | yes | — |
| 3 | [545C Woodcutters](https://codeforces.com/problemset/problem/545/C) | 1500 | dp, greedy | DP | greedy, but only in one direction | yes | [545C_woodcutters](Codeforces/545C_woodcutters.cpp) |
| 4 | [1106D Lunar New Year and a Wander](https://codeforces.com/problemset/problem/1106/D) | 1500 | data structures, dfs, graphs, greedy, shortest paths | DFS visiting the smallest neighbour first | min-heap over the whole frontier (Prim-style BFS) | not yet | — |
| 5 | [371D Vessels](https://codeforces.com/problemset/problem/371/D) | 1800 | data structures, dsu, implementation, trees | simulation | DSU "next non-full" pointer | yes | — |
| 6 | [1418C Mortal Kombat Tower](https://codeforces.com/problemset/problem/1418/C) | 1500 | dp, graphs, greedy, shortest paths | greedy | DP = shortest path = closed form | yes | [1418C_mortal_kombat_tower](Codeforces/1418C_mortal_kombat_tower.cpp), [1418C_mortal_kombat_tower_2](Codeforces/1418C_mortal_kombat_tower_2.cpp) |
| 7 | [1076D Edge Deletion](https://codeforces.com/problemset/problem/1076/D) | 1800 | graphs, greedy, shortest paths | choosing an edge subset / MST | Dijkstra's shortest-path tree, keep the first k tree edges in settle order | not yet | [1076D_edge_deletion](Codeforces/1076D_edge_deletion.cpp) |
| 8 | [1594D The Number of Imposters](https://codeforces.com/problemset/problem/1594/D) | 1700 | constructive algorithms, dfs, dp, dsu, graphs | logic puzzle / backtracking | parity DSU / bipartite coloring | yes | — |
| 9 | [1242B 0-1 MST](https://codeforces.com/problemset/problem/1242/B) | 1900 | dfs, dsu, graphs, sortings | Kruskal / Prim on a complete graph | components of the complement graph, minus 1 | not yet | — |
| 10 | [1144F Graph Without Long Directed Paths](https://codeforces.com/problemset/problem/1144/F) | 1700 | dfs, graphs | searching over edge orientations | bipartite 2-colouring: every vertex is all-out or all-in | not yet | — |
| 11 | [109C Lucky Tree](https://codeforces.com/problemset/problem/109/C) | 1900 | dp, dsu, trees | tree DP | DSU | yes | — |
| 12 | [1526C2 Potions](https://codeforces.com/problemset/problem/1526/C2) | 1600 | data structures, greedy | DP | greedy with regret (heap) | yes | — |
| 13 | [1324F Maximum White Subtree](https://codeforces.com/problemset/problem/1324/F) | 1800 | dfs, dp, graphs, trees | one DFS per root, O(n²) | rerooting DP: one DFS down, one DFS up | not yet | — |
| 14 | [1213G Path Queries](https://codeforces.com/problemset/problem/1213/G) | 1800 | divide and conquer, dsu, graphs, sortings, trees | centroid decomposition | offline sort + DSU | yes | — |
| 15 | [1029E Tree with Small Distances](https://codeforces.com/problemset/problem/1029/E) | 2100 | dp, graphs, greedy | tree DP over cover states | greedy: take the deepest uncovered vertex, connect its parent to the root | not yet | — |
| 16 | [1251E2 Voting](https://codeforces.com/problemset/problem/1251/E2) | 2400 | binary search, data structures, greedy | cheapest-first greedy / DP | sweep + heap greedy | yes | [1251E2_voting](Codeforces/1251E2_voting.cpp) |
| 17 | [1336A Linova and Kingdom](https://codeforces.com/problemset/problem/1336/A) | 1600 | dfs, dp, greedy, sortings, trees | tree DP / knapsack over subtrees | greedy: score each vertex by depth − (subtree size − 1), take the top k | not yet | — |
| 18 | [1520G To Go Or Not To Go?](https://codeforces.com/problemset/problem/1520/G) | 2200 | brute force, dfs, graphs, greedy, implementation, shortest paths | Dijkstra with all portal-to-portal edges | two BFSes (from start, from end) + the cheapest portal on each side | not yet | — |
| 19 | [1203F2 Complete the Projects](https://codeforces.com/problemset/problem/1203/F2) | 2300 | dp, greedy | greedy | greedy order **+** knapsack DP | yes | [1203F2_complete_the_projects](Codeforces/1203F2_complete_the_projects.cpp) |
| 20 | [1176E Cover it!](https://codeforces.com/problemset/problem/1176/E) | 1700 | dfs, dsu, graphs, shortest paths, trees | minimum dominating set (NP-hard), so search | BFS layers: odd depths vs even depths, take the smaller side | not yet | — |

</details>

---

### 1526C2 Potions: DP vs greedy
**Task.** Walk past potions left to right, some with negative effect. Health starts at 0 and must never go below 0. Drink as many potions as possible.
**Why the confusion is legitimate.** The easy version (C1, n ≤ 2000) is officially tagged `dp` (along with `greedy`), and an O(n²) DP works there: `dp[k]` = best health after drinking k potions. In the hard version (C2, n ≤ 2·10⁵) the `dp` tag disappears, because an O(n²) DP no longer fits.
**Proof.** The natural greedy, "drink if it doesn't kill you", fails on `[2, -2, -1, -1]`: it scores 2, but the answer is 3 (skip the −2). The correct greedy drinks everything, and whenever health drops below 0 it un-drinks the most negative potion *still drunk* (min-heap). It matches brute force, the DP, and two public solutions on GitHub.
**Lesson.** When a greedy choice can be undone later at a known cost, use "greedy with regret".

### 1251E2 Voting: DP vs greedy vs binary search
**Task.** Voter i votes for you for free once at least mᵢ other people vote for you, or immediately if you pay pᵢ. Make everyone vote at minimum cost.
**Why the confusion is legitimate.** E1 is tagged `dp`. E2 drops `dp` and adds `binary search`. The two versions officially point to different topics.
**Proof.** Take m = `[1, 2, 2]`, p = `[1, 2, 3]`. "Buy the cheapest" pays 1 + 2 = 3. Buying voter 2 alone (cost 2) is optimal: voter 1 then joins for free, and then voter 3. The cheapest voter is often exactly the one who would have joined for free anyway. The intended greedy processes voters in groups of equal m, highest m first, buying the cheapest candidates from a min-heap whenever the cascade blocks (derivation below). It matches brute force and was accepted by the judge.
**Lesson.** A local cost doesn't tell you whether an item would have come for free later.

### 1418C Mortal Kombat Tower: DP vs greedy vs shortest paths
**Task.** You and a friend take turns, the friend first. Each turn clears 1 or 2 bosses in order. The friend pays 1 per hard boss they clear. Minimise the total paid.
**Why the confusion is legitimate.** It carries **four** official tags: `dp, graphs, greedy, shortest paths`. All three styles of solution are correct.
**Proof.** DP over (index, whose turn) and the closed form `a[0] + Σ ⌊L/3⌋` (summed over each maximal run of L hard bosses in a[1..]) both agree with brute force. The DP *is* a shortest path over the (index, turn) state graph, so the shortest-paths tag describes the same solution. A local greedy ("friend takes 2 only if both bosses are easy; you always take 2") fails on `[0,1,0,1]`: it scores 1, but the answer is 0.
**Lesson.** A DP is a shortest path on its state DAG, and a closed-form greedy is often just the DP's answer simplified.

### 1203F2 Complete the Projects: greedy **and** DP
**Task.** Project i requires rating ≥ aᵢ and changes the rating by bᵢ. The rating must stay ≥ 0. Complete as many projects as possible, in any order.
**Why the confusion is legitimate.** F1 (can you complete all of them?) is tagged `greedy` only. F2 (the maximum number) adds `dp`. The answer is not one topic or the other: it needs both.
**Proof.** Greedy fixes the *order*: positive projects by aᵢ ascending, negative ones by aᵢ+bᵢ descending (an exchange argument). DP (knapsack) picks the *subset* of negative projects. A pure greedy ("take each loss in that order if you can") fails on r=6 with `[(2,-4), (5,-5), (1,-2)]`. In a+b order it does (5,−5) first, which drops the rating to 1, and then it can't afford anything else: 1 project. The answer is 2: skip (5,−5) and do (1,−2) then (2,−4).
**Lesson.** Use greedy to decide the order, then DP to decide what to take.

### 545C Woodcutters: greedy vs DP (both work)
**Task.** Trees stand on a line. Fell each tree left, fell it right, or leave it standing. A fallen tree's segment can't touch any occupied point. Maximise the number of trees felled.
**Why the confusion is legitimate.** It is tagged `dp, greedy`, and both are correct. However, the greedy is only right in one direction.
**Proof.** "Fell left if possible, else right" agrees with brute force and with the DP. "Fell right if possible, else left" fails on trees `(x=1,h=1), (3,1), (4,2)`: it scores 2, but the answer is 3.
**Lesson.** A greedy choice is safe only if it takes nothing away from the future. Falling left uses space that is already behind you, and falling right uses space the next tree might need.

### 109C Lucky Tree: tree DP vs DSU
**Task.** In a weighted tree, count ordered triples (i, j, k) such that both the path i→j and the path i→k contain a "lucky" edge (weight made only of the digits 4 and 7).
**Why the confusion is legitimate.** It is tagged `dp, dsu, trees`. Path counting on a tree points straight at rerooting DP, and the `dp` tag says that route works too (I haven't verified a DP version here).
**Proof.** Delete the lucky edges. If i's component has size s, then j and k can be any two of the n−s vertices outside it, so the answer is `Σ (n−s)(n−s−1)`. This is verified against an O(n³) brute force.
**Lesson.** "The path contains at least one X" is the complement of "the path contains none", which is a connected-components question.

### 1213G Path Queries: divide and conquer vs DSU
**Task.** For each query q, count the pairs u<v whose path has maximum edge weight ≤ q.
**Why the confusion is legitimate.** It is tagged `divide and conquer, dsu, graphs, sortings, trees`. Pair-path counting on a tree is the classic setting for centroid decomposition.
**Proof.** Sort the edges and the queries. Adding an edge that joins components of sizes a and b adds a·b new pairs. This is verified against brute force.
**Lesson.** "Max edge on the path ≤ q" means "connected using only edges ≤ q", which is Kruskal order plus DSU.

### 1594D The Number of Imposters: puzzle vs graph vs DSU
**Task.** Imposters always lie and crewmates always tell the truth. Given comments of the form "i says j is an imposter/crewmate", find the maximum possible number of imposters, or −1 if the comments are contradictory.
**Why the confusion is legitimate.** It is tagged `constructive, dfs, dp, dsu, graphs`, five topics. It reads like a backtracking puzzle.
**Proof.** "Says crewmate" means i and j have the same role. "Says imposter" means they have opposite roles. That turns the puzzle into bipartite 2-coloring, or DSU with a parity bit. In each component, take the larger side. This is verified against brute force over all 2ⁿ role assignments.
**Lesson.** Pairwise "same/opposite" constraints should make you think of parity DSU.

### 371D Vessels: simulation vs DSU
**Task.** Vessels are stacked, and overflow pours into the next one down. Handle "pour x into vessel p" and "how much is in vessel k" queries.
**Why the confusion is legitimate.** It is tagged `data structures, dsu, implementation, trees`. The direct simulation gives correct answers. It only fails on time.
**Proof.** With every vessel full and repeated pours into the top, naive simulation does 9,003,000 steps at n=m=3000, while DSU does 3,000. At the real limits (n = m = 2·10⁵) that becomes about 4·10¹⁰ steps. DSU makes each full vessel point to the next one and agrees with simulation on every random case.
**Lesson.** When something becomes "done forever", skip over it with a DSU next-pointer.

### 1012B Chemical table: matrix vs graph
**Task.** On an n×m grid, if you own three corners of a rectangle you get the fourth for free. Find the minimum number of cells to buy so that you end up owning every cell.
**Why the confusion is legitimate.** It is tagged `constructive, dfs, dsu, graphs, matrices`. It reads like a matrix or counting problem.
**Proof.** Make rows and columns vertices, and make each owned cell an edge between its row and its column. Two facts give the answer `components − 1`:
- The rectangle rule never merges two components.
- Inside one component, the rule eventually produces every cell (row, column) of that component.

Any heuristic that counts empty rows and columns fails on a 2×2 grid owning only the diagonal (1,1) and (2,2): there are no empty rows or columns, but the answer is 1, because rows 1 and 2 are in different components. The formula is verified against brute force over every purchase set.
**Lesson.** In a grid problem, try treating rows and columns as vertices.

---

**What they share.** None of these statements names its topic. Each time, the topic follows from one question: *what does the brute force waste?* Re-solved subproblems call for DP. A choice that can be proven safe calls for greedy. Repeated "same group?" checks or "done forever" skips call for DSU.

---

## Approach first, data structure last

**Thesis.** The approach doesn't pick a data structure directly. It picks a **set of operations**, and the data structure is whatever supports those operations cheaply:

> **approach → required operations → data structure / technique**

Each derivation below goes **story → what matters → required operations → only now, the technique**. Steps marked **⚡** are real reframes, not forced deductions.

### Potions
1. Walk left to right. Drink while health stays ≥ 0.
2. When I'm stuck, compare the current potion with the worst potion still kept. If the current one is less harmful, swap: the count stays the same and health goes up.
3. After a swap I'll need the *next* worst kept potion. So a single "minimum so far" variable isn't enough.
4. **Operations:** insert, peek-min, pop-min.
5. **Now:** priority queue (min-heap, or `multiset`). The technique is greedy with regret.

### Voting
1. A voter joins free once ≥ mᵢ others vote (mᵢ < n is guaranteed). High-m voters are the bottleneck, so sort the pairs (mᵢ, pᵢ) by m descending, and by p ascending within equal m.
2. **Start at i = 0.** Say the largest m is m_max = n − 3, and f voters share it: positions 0..f−1. Call them the first group.
3. **Who already votes for us?** Assume everyone after the first group does: n − f voters (they have lower m; they get checked when we reach them). Nobody has been bought yet.
4. **Is the cascade blocked here?** Every voter in the first group needs n − 3 votes. We have n − f.
   - f ≤ 3: n − f ≥ n − 3, so the whole group joins free. Buy nothing.
   - f > 3: we are short by **need = (n − 3) − (n − f) = f − 3**. Nobody in the group joins, so the cascade is stuck.
5. **Answer the need.** Buy f − 3 voters. Buying someone after the group doesn't help, because they're already counted in the n − f. All f voters in the group have the same m, so they're interchangeable: buy the f − 3 cheapest, positions 0..f−4. Now we have (n − f) + (f − 3) = n − 3 votes, and the remaining 3 (the most expensive ones) join free.
   - Example: n = 7, m_max = 4, f = 5. We have 2 votes, need 5 − 3 = 2, buy the 2 cheapest, reach 4 votes, and the other 3 join free.

### Mortal Kombat Tower
1. Each turn has one binary choice: clear 1 or 2 bosses.
2. The cost of the rest depends only on (index, whose turn).
3. **Operations:** states with two transitions each.
4. **Now:** DP, which is the same as shortest path over those states.
5. **⚡ Optional:** solving small cases shows the friend pays for boss 0 if it's hard (they must move first), plus ⌊L/3⌋ for each later run of L hard bosses. In a run, you clear 2 and the friend is forced to take only 1 of every 3. That is the DP's answer simplified.

### Complete the Projects
1. Split by sign. Gains only make me stronger, so take every one I can reach, easiest first.
2. Order of losses: an exchange argument shows that doing the larger aᵢ+bᵢ first is never worse.
3. With the order fixed, it's a take-or-skip walk like Potions. But each project has its own entry requirement aᵢ, so items are *not* interchangeable, and swapping out the worst one breaks.
4. **Operations:** for each count taken so far, keep the best rating.
5. **Now:** greedy for the order, knapsack DP for the choice.

### Woodcutters
1. Going left to right, the future depends only on the rightmost occupied point.
2. **Operations:** state = (tree, last occupied point), three transitions, so it's a DP.
3. Dominance: falling left (when possible) gives +1 and leaves the occupied point at xᵢ, the same as standing, so it beats standing outright. It also beats falling right, which gives the same +1 but pushes the occupied point to xᵢ+hᵢ. Failing that, right beats standing: it can block only tree i+1's *left* fall (tree i+1 occupies its own point either way, so nothing further is affected). That loses at most 1 later in exchange for 1 now.
4. **Now:** a DP where one choice always dominates is a greedy.

### Lucky Tree
1. For a fixed i, j and k come independently from the same set S(i), so the count is |S(i)|·(|S(i)|−1).
2. Complement: "path has ≥ 1 lucky edge" is the opposite of "connected through unlucky edges only", so |S(i)| = n − (size of i's group).
3. **Operations:** group vertices by the unlucky edges and read off group sizes.
4. **Now:** DSU or DFS.

### Path Queries
1. "Max ≤ q" means "every edge ≤ q", which in a tree means "connected using only edges ≤ q". The answer is the sum of C(size, 2) over the groups.
2. As q grows, groups only merge, so answer the queries in sorted order.
3. **Operations:** merge two groups and know their sizes. Each merge adds a·b pairs.
4. **Now:** offline DSU.

### The Number of Imposters
1. Case analysis: "says imposter" means the two have different roles; "says crewmate" means they have the same role.
2. In a connected group, one person's role fixes everyone's. That gives two assignments per group, or a contradiction.
3. There's nothing to branch on, so there's no backtracking. For each group, take the assignment with more imposters.
4. **Operations:** group people, track same/opposite relative to the group, detect contradictions.
5. **Now:** parity DSU or 2-coloring.

### Vessels
1. Direct simulation is correct. The cost is walking past full vessels again and again.
2. Water is never removed, so a full vessel stays full forever.
3. **Operations:** find the first non-full vessel at or after p, and mark a vessel full permanently.
4. **Now:** a DSU next-pointer, or an ordered set.

### Chemical table
1. **⚡** Ask what the rule *preserves*. Treat a cell (r, c) as a link between row r and column c. The three given corners already connect r₂ to c₂, so **the rule never merges groups**.
2. Inside one group, the rule eventually produces every (row, column) cell of the group. So everything is owned exactly when all rows and columns form one group. Each purchase merges at most two groups.
3. **Now:** count components (DSU or DFS); the answer is components − 1.

### Verdict

The thesis holds for all 10: the data structure or technique can only be named at the last step. The difficulty sits in the reduction, not in recalling the data structure:

| Where the difficulty is | Problems |
|---|---|
| Natural reduction: each step follows from the last | Potions, Mortal Kombat, Lucky Tree, Path Queries, Imposters, Vessels |
| Needs a proof step (exchange or dominance) | Complete the Projects, Woodcutters |
| Needs a real reframe ⚡ | Voting, Chemical table |

**Moves worth drilling** (they do most of the work in the hard reductions):
- complement it,
- sort or sweep by something,
- ask what the future depends on,
- ask what the operation preserves,
- check whether one choice dominates,
- when the candidate sets are nested, start from the tightest one.
