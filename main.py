"""64-Maze Blitz: fastest Python maze solver.

Reads one case from /input/<id>.in, writes answers to /output/<id>.out.
Bidirectional BFS over a flat grid padded with walls: expand one full
level at a time from the side with the smaller frontier; the first level
that touches the other side yields the shortest path (min candidate over
that whole level). Versioned flat int arrays, C-level parsing.
"""

import os

_TR = bytes.maketrans(b"#", b"\x00")


def _solve_one(grid, w, n, s, e):
    """Shortest steps from s to e on flat padded grid (0=wall, else open)."""
    if s == e:
        return 0
    df = [-1] * n
    db = [-1] * n
    df[s] = 0
    db[e] = 0
    fwd = [s]
    bwd = [e]
    dep_f = 0
    dep_b = 0
    while fwd and bwd:
        if len(fwd) <= len(bwd):
            # Expand one level forward (neighbours unrolled: no tuple).
            nxt = []
            ap = nxt.append
            best = -1
            nd = dep_f + 1
            for u in fwd:
                v = u - w
                if grid[v] and df[v] < 0:
                    d = db[v]
                    if d >= 0:
                        c = nd + d
                        if best < 0 or c < best:
                            best = c
                    else:
                        df[v] = nd
                        ap(v)
                v = u + w
                if grid[v] and df[v] < 0:
                    d = db[v]
                    if d >= 0:
                        c = nd + d
                        if best < 0 or c < best:
                            best = c
                    else:
                        df[v] = nd
                        ap(v)
                v = u - 1
                if grid[v] and df[v] < 0:
                    d = db[v]
                    if d >= 0:
                        c = nd + d
                        if best < 0 or c < best:
                            best = c
                    else:
                        df[v] = nd
                        ap(v)
                v = u + 1
                if grid[v] and df[v] < 0:
                    d = db[v]
                    if d >= 0:
                        c = nd + d
                        if best < 0 or c < best:
                            best = c
                    else:
                        df[v] = nd
                        ap(v)
            if best >= 0:
                return best
            if not nxt:
                return -1
            fwd = nxt
            dep_f = nd
        else:
            # Expand one level backward.
            nxt = []
            ap = nxt.append
            best = -1
            nd = dep_b + 1
            for u in bwd:
                v = u - w
                if grid[v] and db[v] < 0:
                    d = df[v]
                    if d >= 0:
                        c = nd + d
                        if best < 0 or c < best:
                            best = c
                    else:
                        db[v] = nd
                        ap(v)
                v = u + w
                if grid[v] and db[v] < 0:
                    d = df[v]
                    if d >= 0:
                        c = nd + d
                        if best < 0 or c < best:
                            best = c
                    else:
                        db[v] = nd
                        ap(v)
                v = u - 1
                if grid[v] and db[v] < 0:
                    d = df[v]
                    if d >= 0:
                        c = nd + d
                        if best < 0 or c < best:
                            best = c
                    else:
                        db[v] = nd
                        ap(v)
                v = u + 1
                if grid[v] and db[v] < 0:
                    d = df[v]
                    if d >= 0:
                        c = nd + d
                        if best < 0 or c < best:
                            best = c
                    else:
                        db[v] = nd
                        ap(v)
            if best >= 0:
                return best
            if not nxt:
                return -1
            bwd = nxt
            dep_b = nd
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(n for n in os.listdir(in_dir) if n.endswith(".in"))
    in_name = names[0]
    with open(os.path.join(in_dir, in_name), "rb") as f:
        lines = f.read().split(b"\n")

    t = int(lines[0])
    pos = 1
    out = []
    append = out.append
    for _ in range(t):
        sp = lines[pos].split(b" ")
        pos += 1
        r = int(sp[0])
        c = int(sp[1])
        w = c + 2
        n = (r + 2) * w
        grid = bytearray(n)
        s = -1
        e = -1
        for i in range(r):
            row = lines[pos]
            pos += 1
            j = row.find(b"S")
            if j >= 0:
                s = (i + 1) * w + 1 + j
            j = row.find(b"E")
            if j >= 0:
                e = (i + 1) * w + 1 + j
            grid[(i + 1) * w + 1:(i + 1) * w + 1 + c] = row.translate(_TR)
        append(str(_solve_one(grid, w, n, s, e)))
    with open(os.path.join(out_dir, in_name[:-3] + ".out"), "wb") as f:
        f.write(("\n".join(out) + "\n").encode())


if __name__ == "__main__":
    main()
