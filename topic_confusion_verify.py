"""Brute-force verification for the 10 'topic confusion' Codeforces problems.

For each problem: brute force (ground truth) vs the tempting approach (should
fail -> print smallest counterexample found) vs the intended approach(es)
(should agree on every random case).
"""
import heapq
import itertools
import random
from collections import defaultdict

random.seed(1)
TRIALS = 3000


def check(name, gen, brute, correct, tempting=None):
    counter = None
    for _ in range(TRIALS):
        case = gen()
        truth = brute(*case)
        for label, fn in correct.items():
            got = fn(*case)
            assert got == truth, f"{name}: {label} WRONG on {case}: {got} vs {truth}"
        if tempting and counter is None:
            for label, fn in tempting.items():
                got = fn(*case)
                if got != truth:
                    counter = (label, case, got, truth)
    print(f"[{name}] intended {list(correct)} agree with brute on {TRIALS} cases")
    if tempting:
        if counter:
            label, case, got, truth = counter
            print(f"    tempting '{label}' FAILS: input={case} -> {got}, correct {truth}")
        else:
            print(f"    tempting {list(tempting)} never failed (!)")


# 1. 1526C2 Potions: health starts 0, must stay >= 0; maximize potions drunk.
def potions_brute(a):
    best = 0
    for mask in range(1 << len(a)):
        h, ok = 0, True
        for i, x in enumerate(a):
            if mask >> i & 1:
                h += x
                ok &= h >= 0
        if ok:
            best = max(best, bin(mask).count("1"))
    return best

def potions_naive(a):  # drink whenever it doesn't kill you
    h = c = 0
    for x in a:
        if h + x >= 0:
            h += x; c += 1
    return c

def potions_heap(a):  # drink all, regret the most negative when health < 0
    h, pq = 0, []
    for x in a:
        h += x; heapq.heappush(pq, x)
        if h < 0:
            h -= heapq.heappop(pq)
    return len(pq)

def potions_dp(a):  # dp[k] = max health having drunk k -- O(n^2), fine for C1
    NEG = float("-inf"); dp = [0] + [NEG] * len(a)
    for x in a:
        for k in range(len(a) - 1, -1, -1):
            if dp[k] != NEG and dp[k] + x >= 0:
                dp[k + 1] = max(dp[k + 1], dp[k] + x)
    return max(k for k, v in enumerate(dp) if v != NEG)

check("1526C Potions",
      lambda: ([random.randint(-5, 5) for _ in range(random.randint(1, 8))],),
      potions_brute, {"heap greedy": potions_heap, "O(n^2) dp": potions_dp},
      {"drink-if-safe greedy": potions_naive})


# 2. 1251E Voting: voter i joins free once >= m_i others vote, or pay p_i.
def vote_closure(m, bought):
    s = set(bought); changed = True
    while changed:
        changed = False
        for i in range(len(m)):
            if i not in s and m[i] <= len(s):
                s.add(i); changed = True
    return len(s) == len(m)

def voting_brute(m, p):
    n = len(m); best = float("inf")
    for mask in range(1 << n):
        b = [i for i in range(n) if mask >> i & 1]
        if vote_closure(m, b):
            best = min(best, sum(p[i] for i in b))
    return best

def voting_naive(m, p):  # keep buying the cheapest non-voter until everyone votes
    bought = []
    while not vote_closure(m, bought):
        s = set(bought); changed = True
        while changed:
            changed = False
            for i in range(len(m)):
                if i not in s and m[i] <= len(s):
                    s.add(i); changed = True
        i = min((i for i in range(len(m)) if i not in s), key=lambda i: p[i])
        bought.append(i)
    return sum(p[i] for i in bought)

def voting_heap(m, p):
    n = len(m); by_m = defaultdict(list)
    for mi, pi in zip(m, p):
        by_m[mi].append(pi)
    below = [0] * (n + 1)  # below[k] = #voters with m_i < k
    for k in range(1, n + 1):
        below[k] = below[k - 1] + len(by_m[k - 1])
    pq, bought, cost = [], 0, 0
    for k in range(n - 1, -1, -1):
        for pi in by_m[k]:
            heapq.heappush(pq, pi)
        while below[k] + bought < k:
            cost += heapq.heappop(pq); bought += 1
    return cost

def voting_price_order(m, p):
    # No sweep over m: free voters must satisfy |free among m>=k| <= cap_k
    # for nested sets {m>=k} (a laminar matroid), so plain greedy by price works.
    n = len(m)
    suf = [sum(1 for x in m if x >= k) for k in range(n + 1)]
    cap = [suf[k] - max(0, k - (n - suf[k])) for k in range(n + 1)]
    free_cnt, cost = [0] * (n + 1), 0
    for pi, mi in sorted(zip(p, m), reverse=True):
        if all(free_cnt[k] + 1 <= cap[k] for k in range(mi + 1)):
            for k in range(mi + 1):
                free_cnt[k] += 1
        else:
            cost += pi
    return cost

def gen_voting():
    n = random.randint(1, 7)
    return ([random.randint(0, n - 1) for _ in range(n)],
            [random.randint(1, 9) for _ in range(n)])

check("1251E Voting", gen_voting, voting_brute, {"heap greedy": voting_heap, "price-order matroid greedy": voting_price_order},
      {"buy-cheapest greedy": voting_naive})


# 3. 1418C Mortal Kombat Tower: friend moves first, each session kills 1 or 2
#    bosses, friend pays 1 per hard boss (a_i = 1). Minimise payment.
def mk_brute(a):
    n = len(a)
    def go(i, friend):
        if i >= n:
            return 0
        best = float("inf")
        for k in (1, 2):
            if i + k <= n:
                cost = sum(a[i:i + k]) if friend else 0
                best = min(best, cost + go(i + k, not friend))
        return best
    return go(0, True)

def mk_dp(a):
    n = len(a); INF = float("inf")
    dp = [[INF, INF] for _ in range(n + 1)]  # dp[i][0]=friend to move at i
    dp[0][0] = 0
    for i in range(n):
        for t in (0, 1):
            if dp[i][t] == INF:
                continue
            for k in (1, 2):
                if i + k <= n:
                    c = sum(a[i:i + k]) if t == 0 else 0
                    dp[i + k][1 - t] = min(dp[i + k][1 - t], dp[i][t] + c)
    return min(dp[n])

def mk_formula(a):  # a[0] forced; each later run of L hard bosses costs L // 3
    ans, i, n = a[0], 1, len(a)
    while i < n:
        if a[i] == 1:
            j = i
            while j < n and a[j] == 1:
                j += 1
            ans += (j - i) // 3; i = j
        else:
            i += 1
    return ans

def mk_naive(a):  # local greedy: friend takes 2 only if both easy; you always take 2
    i, friend, cost = 0, True, 0
    while i < len(a):
        if friend:
            k = 2 if i + 1 < len(a) and a[i] == 0 and a[i + 1] == 0 else 1
            cost += sum(a[i:i + k])
        else:
            k = 2
        i += k; friend = not friend
    return cost

check("1418C Mortal Kombat Tower",
      lambda: ([random.randint(0, 1) for _ in range(random.randint(1, 12))],),
      mk_brute, {"dp": mk_dp, "run-length greedy": mk_formula},
      {"local greedy": mk_naive})


# 4. 1203F2 Complete the Projects: need rating >= a_i to start, rating += b_i,
#    must stay >= 0. Max number of projects (any order, any subset).
def proj_brute(r, ps):
    n = len(ps)
    rating = lambda mask: r + sum(ps[i][1] for i in range(n) if mask >> i & 1)
    ok = [False] * (1 << n); ok[0] = True; best = 0
    for mask in range(1 << n):
        if not ok[mask]:
            continue
        best = max(best, bin(mask).count("1")); cur = rating(mask)
        for j in range(n):
            if not mask >> j & 1 and cur >= ps[j][0] and cur + ps[j][1] >= 0:
                ok[mask | 1 << j] = True
    return best

def proj_positives(r, ps):
    pos = sorted((p for p in ps if p[1] >= 0), key=lambda p: p[0])
    cnt = 0
    for a, b in pos:
        if r >= a:
            r += b; cnt += 1
    return r, cnt

def proj_naive(r, ps):  # greedy all the way: negatives in a+b desc order, take if possible
    r, cnt = proj_positives(r, ps)
    for a, b in sorted((p for p in ps if p[1] < 0), key=lambda p: -(p[0] + p[1])):
        if r >= a and r + b >= 0:
            r += b; cnt += 1
    return cnt

def proj_dp(r, ps):  # greedy order (exchange argument) + knapsack choice
    r, cnt = proj_positives(r, ps)
    neg = sorted((p for p in ps if p[1] < 0), key=lambda p: -(p[0] + p[1]))
    NEG = -1; dp = [r] + [NEG] * len(neg)  # dp[c] = max rating after c negatives
    for a, b in neg:
        for c in range(len(neg) - 1, -1, -1):
            if dp[c] >= a and dp[c] + b >= 0:
                dp[c + 1] = max(dp[c + 1], dp[c] + b)
    return cnt + max(c for c, v in enumerate(dp) if v >= 0)

def gen_proj():
    n = random.randint(1, 7)
    return (random.randint(1, 10),
            [(random.randint(1, 12), random.randint(-8, 5)) for _ in range(n)])

check("1203F2 Complete the Projects", gen_proj, proj_brute,
      {"sort + knapsack dp": proj_dp}, {"pure greedy": proj_naive})


# 5. 545C Woodcutters: fell left [x-h,x] or right [x,x+h], no shared points.
def wood_brute(t):
    best = 0
    for choice in itertools.product((0, 1, 2), repeat=len(t)):
        segs = []
        for (x, h), c in zip(t, choice):
            segs.append((x, x) if c == 0 else (x - h, x) if c == 1 else (x, x + h))
        segs.sort()
        if all(segs[i][1] < segs[i + 1][0] for i in range(len(segs) - 1)):
            best = max(best, sum(c > 0 for c in choice))
    return best

def wood_greedy(t, prefer_left=True):
    n, last, cnt = len(t), float("-inf"), 0
    for i, (x, h) in enumerate(t):
        nxt = t[i + 1][0] if i + 1 < n else float("inf")
        left_ok, right_ok = x - h > last, x + h < nxt
        if prefer_left and left_ok:
            cnt += 1; last = x
        elif right_ok:
            cnt += 1; last = x + h
        elif not prefer_left and left_ok:
            cnt += 1; last = x
        else:
            last = x
    return cnt

def wood_dp(t):  # dp over (tree i, how it fell) -> rightmost occupied point
    n = len(t); NEG = float("-inf")
    best = {0: (0, NEG)}  # state -> (count, right end); keep best per state
    states = [(0, NEG)]   # list of (count, last_end) Pareto states
    for i, (x, h) in enumerate(t):
        nxt = t[i + 1][0] if i + 1 < n else float("inf")
        new = []
        for c, last in states:
            new.append((c, x))
            if x - h > last:
                new.append((c + 1, x))
            if x + h < nxt:
                new.append((c + 1, x + h))
        # keep, for each count, the smallest right end
        m = {}
        for c, e in new:
            m[c] = min(m.get(c, float("inf")), e)
        states = list(m.items())
    return max(c for c, _ in states)

def gen_wood():
    n = random.randint(1, 6)
    xs = sorted(random.sample(range(1, 25), n))
    return ([(x, random.randint(1, 6)) for x in xs],)

check("545C Woodcutters", gen_wood, wood_brute,
      {"left-first greedy": wood_greedy, "dp": wood_dp},
      {"right-first greedy": lambda t: wood_greedy(t, prefer_left=False)})


# 6. 109C Lucky Tree: ordered triples (i,j,k) distinct, lucky edge on i-j and i-k.
def is_lucky(w):
    return set(str(w)) <= {"4", "7"}

def tree_path_edges(n, edges, u, v):
    adj = defaultdict(list)
    for a, b, w in edges:
        adj[a].append((b, w)); adj[b].append((a, w))
    stack, par = [u], {u: (None, None)}
    while stack:
        x = stack.pop()
        for y, w in adj[x]:
            if y not in par:
                par[y] = (x, w); stack.append(y)
    ws = []
    while v != u:
        v, w = par[v]; ws.append(w)
    return ws

def random_tree(n, wgen):
    return [(i, random.randrange(i), wgen()) for i in range(1, n)]

def lucky_brute(n, edges):
    has = {(u, v): any(map(is_lucky, tree_path_edges(n, edges, u, v)))
           for u in range(n) for v in range(n) if u != v}
    return sum(has[i, j] and has[i, k]
               for i in range(n) for j in range(n) for k in range(n)
               if len({i, j, k}) == 3)

def dsu_sizes(n, edges):
    p = list(range(n))
    def f(x):
        while p[x] != x:
            p[x] = p[p[x]]; x = p[x]
        return x
    for a, b in edges:
        p[f(a)] = f(b)
    size = defaultdict(int)
    for x in range(n):
        size[f(x)] += 1
    return [size[f(x)] for x in range(n)]

def lucky_dsu(n, edges):  # cut lucky edges; outside my component = reachable via luck
    sz = dsu_sizes(n, [(a, b) for a, b, w in edges if not is_lucky(w)])
    return sum((n - s) * (n - s - 1) for s in sz)

check("109C Lucky Tree",
      lambda: (lambda n: (n, random_tree(n, lambda: random.choice([4, 7, 47, 1, 5, 12]))))(random.randint(1, 8)),
      lucky_brute, {"dsu on non-lucky edges": lucky_dsu})


# 7. 1213G Path Queries: #pairs u<v with max edge weight on path <= q.
def pq_brute(n, edges, qs):
    return [sum(max(tree_path_edges(n, edges, u, v)) <= q
                for u in range(n) for v in range(u + 1, n)) for q in qs]

def pq_dsu(n, edges, qs):
    p, sz = list(range(n)), [1] * n
    def f(x):
        while p[x] != x:
            p[x] = p[p[x]]; x = p[x]
        return x
    es = sorted(edges, key=lambda e: e[2]); out = {}; cur = ei = 0
    for q in sorted(set(qs)):
        while ei < len(es) and es[ei][2] <= q:
            a, b = f(es[ei][0]), f(es[ei][1])
            cur += sz[a] * sz[b]; p[a] = b; sz[b] += sz[a]; ei += 1
        out[q] = cur
    return [out[q] for q in qs]

check("1213G Path Queries",
      lambda: (lambda n: (n, random_tree(n, lambda: random.randint(1, 6)),
                          [random.randint(1, 6) for _ in range(4)]))(random.randint(2, 7)),
      pq_brute, {"offline sort + dsu": pq_dsu})


# 8. 1594D Imposters: imposters always lie, crewmates always tell truth.
def imp_brute(n, cs):
    best = -1
    for mask in range(1 << n):  # bit set = imposter
        if all(((mask >> i & 1) != (mask >> j & 1)) == (t == "imposter")
               for i, j, t in cs):
            best = max(best, bin(mask).count("1"))
    return best

def imp_dsu(n, cs):  # DSU with parity: 'imposter' claim => different roles
    p, par = list(range(n)), [0] * n
    def f(x):
        if p[x] == x:
            return x, 0
        r, d = f(p[x]); p[x] = r; par[x] ^= d
        return r, par[x]
    for i, j, t in cs:
        d = 1 if t == "imposter" else 0
        (ri, pi), (rj, pj) = f(i), f(j)
        if ri == rj:
            if pi ^ pj != d:
                return -1
        else:
            p[ri] = rj; par[ri] = pi ^ pj ^ d
    groups = defaultdict(lambda: [0, 0])
    for x in range(n):
        r, d = f(x); groups[r][d] += 1
    return sum(max(g) for g in groups.values())

def gen_imp():
    n = random.randint(1, 6)
    cs = [(i, j, random.choice(["imposter", "crewmate"]))
          for i, j in (random.sample(range(n), 2) for _ in range(random.randint(0, 5)))] if n > 1 else []
    return (n, cs)

check("1594D Imposters", gen_imp, imp_brute, {"parity dsu": imp_dsu})


# 9. 371D Vessels: pour x into vessel p, overflow cascades downward.
def vessels_sim(a, ops, use_dsu):
    n, w = len(a), [0] * len(a)
    nxt = list(range(n + 1)); steps = 0
    def f(x):
        root = x
        while nxt[root] != root:
            root = nxt[root]
        while nxt[x] != root:
            nxt[x], x = root, nxt[x]
        return root
    out = []
    for op in ops:
        if op[0] == 2:
            out.append(w[op[1]]); continue
        _, i, x = op
        i = f(i) if use_dsu else i
        while x > 0 and i < n:
            steps += 1
            add = min(x, a[i] - w[i]); w[i] += add; x -= add
            if w[i] == a[i]:
                if use_dsu:
                    nxt[i] = i + 1; i = f(i)
                else:
                    i += 1
    return out, steps

def gen_vessels():
    n = random.randint(1, 6); a = [random.randint(1, 5) for _ in range(n)]
    ops = [(1, random.randrange(n), random.randint(1, 8)) if random.random() < .6
           else (2, random.randrange(n)) for _ in range(8)]
    return (a, ops)

check("371D Vessels", gen_vessels, lambda a, o: vessels_sim(a, o, False)[0],
      {"dsu next-non-full": lambda a, o: vessels_sim(a, o, True)[0]})
N = 3000; a = [1] * N
ops = [(1, 0, N)] + [(1, 0, 1)] * N  # fill everything, then keep pouring at top
print(f"    worst case n=m={N}: naive steps={vessels_sim(a, ops, False)[1]:,}, "
      f"dsu steps={vessels_sim(a, ops, True)[1]:,}")


# 10. 1012B Chemical table: (r1,c1),(r1,c2),(r2,c1) => (r2,c2). Min purchases.
def chem_closure(n, m, cells):
    s = set(cells); changed = True
    while changed:
        changed = False
        rows, cols = defaultdict(set), defaultdict(set)
        for r, c in s:
            rows[r].add(c); cols[c].add(r)
        for r1, c1 in list(s):
            for c2 in rows[r1]:
                for r2 in cols[c1]:
                    if (r2, c2) not in s:
                        s.add((r2, c2)); changed = True
    return len(s) == n * m

def chem_brute(n, m, cells):
    missing = [(r, c) for r in range(n) for c in range(m) if (r, c) not in cells]
    for k in range(len(missing) + 1):
        for extra in itertools.combinations(missing, k):
            if chem_closure(n, m, set(cells) | set(extra)):
                return k

def _components(v, edges):
    p = list(range(v))
    def f(x):
        while p[x] != x:
            p[x] = p[p[x]]; x = p[x]
        return x
    for a, b in edges:
        p[f(a)] = f(b)
    return len({f(x) for x in range(v)})

def chem_naive(n, m, cells):  # "fill every empty row and column"
    rows = {r for r, _ in cells}; cols = {c for _, c in cells}
    return max(n - len(rows), m - len(cols)) if cells else n + m - 1

def gen_chem():
    n, m = random.randint(1, 3), random.randint(1, 3)
    allc = [(r, c) for r in range(n) for c in range(m)]
    return (n, m, set(random.sample(allc, random.randint(0, len(allc)))))

check("1012B Chemical table", gen_chem, chem_brute,
      {"bipartite components - 1": lambda n, m, c: _components(n + m, [(r, n + cc) for r, cc in c]) - 1},
      {"empty rows/cols count": chem_naive})
