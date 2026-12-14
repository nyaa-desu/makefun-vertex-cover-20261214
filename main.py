"""Exact minimum vertex cover sizes for a batch of small graphs.

Minimum vertex cover = N - maximum independent set (MIS), and an MIS of
G is a maximum clique of the complement graph.  Each connected component
is solved with a bit-parallel branch-and-bound maximum-clique search on
the complement (BBMC style): candidates are a Python-int bitmask, a
greedy colouring of the complement -- a clique cover of G, computed with
bitwise ANDs -- bounds how much the clique can still grow, and vertices
are branched on in decreasing colour order.  Vertices are relabelled by
increasing degree in G first, which makes the colouring much tighter on
sparse graphs; the relabelled adjacency is built from whichever of G or
its complement is sparser.  A greedy independent set seeds the bound.
"""
import os


def greedy_mis(adj, comp, order):
    """Size of a greedy independent set following a fixed vertex order."""
    p = comp
    cnt = 0
    for v in order:
        bit = 1 << v
        if p & bit:
            cnt += 1
            p &= ~(adj[v] | bit)
            if not p:
                break
    return cnt


def components(adj, n):
    """Connected components of the graph, as vertex bitmasks."""
    unseen = (1 << n) - 1
    comps = []
    while unseen:
        lsb = unseen & -unseen
        comp = lsb
        frontier = lsb
        while frontier:
            nxt = 0
            q = frontier
            while q:
                l2 = q & -q
                nxt |= adj[l2.bit_length() - 1]
                q ^= l2
            frontier = nxt & unseen & ~comp
            comp |= frontier
        unseen &= ~comp
        comps.append(comp)
    return comps


def mis_component(adj, comp, n):
    """Exact MIS size of one connected component (vertex mask comp)."""
    vs = []
    q = comp
    while q:
        lsb = q & -q
        vs.append(lsb.bit_length() - 1)
        q ^= lsb
    degs = [(adj[v] & comp).bit_count() for v in vs]
    vs = [vs[i] for i in sorted(range(len(vs)), key=degs.__getitem__)]
    k = len(vs)
    best = greedy_mis(adj, comp, vs)

    # Relabel 0..k-1 in degree order.  ladj = adjacency in G,
    # cadj = adjacency in the complement; build the sparser one first.
    pos = [0] * n
    for i, v in enumerate(vs):
        pos[v] = i
    full = (1 << k) - 1
    ladj = [0] * k
    cadj = [0] * k
    if sum(degs) > k * (k - 1) // 2:
        for i, v in enumerate(vs):
            m = comp & ~adj[v] & ~(1 << v)
            lm = 0
            while m:
                lsb = m & -m
                lm |= 1 << pos[lsb.bit_length() - 1]
                m ^= lsb
            cadj[i] = lm
            ladj[i] = full & ~lm & ~(1 << i)
    else:
        for i, v in enumerate(vs):
            m = adj[v] & comp
            lm = 0
            while m:
                lsb = m & -m
                lm |= 1 << pos[lsb.bit_length() - 1]
                m ^= lsb
            ladj[i] = lm
            cadj[i] = full & ~lm & ~(1 << i)

    def expand(p, depth):
        # Colour-sort candidates: each colour class is a clique of G
        # (independent in the complement), so a vertex coloured c can
        # extend the current clique by at most c.  Entries pack
        # (colour << 6) | vertex; colours ascend along the list.
        nonlocal best
        verts = []
        va = verts.append
        color = 0
        rem = p
        while rem:
            color += 64
            avail = rem
            while avail:
                lsb = avail & -avail
                v = lsb.bit_length() - 1
                va(color | v)
                rem ^= lsb
                avail &= ladj[v]
        for i in range(len(verts) - 1, -1, -1):
            x = verts[i]
            if depth + (x >> 6) <= best:
                return
            v = x & 63
            newp = p & cadj[v]
            if newp:
                expand(newp, depth + 1)
            elif depth + 1 > best:
                best = depth + 1
            p &= ~(1 << v)

    expand(full, 0)
    return best


def mis_size(adj, n):
    total = 0
    for comp in components(adj, n):
        if comp & (comp - 1) == 0:
            total += 1
        else:
            total += mis_component(adj, comp, n)
    return total


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    t = nums[0]
    pos = 1
    out = []
    for _ in range(t):
        n = nums[pos]
        m = nums[pos + 1]
        pos += 2
        adj = [0] * n
        for _ in range(m):
            u = nums[pos]
            v = nums[pos + 1]
            pos += 2
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        out.append(str(n - mis_size(adj, n)))
    return "\n".join(out) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    result = solve(data)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
        f.write(result)


if __name__ == "__main__":
    main()
