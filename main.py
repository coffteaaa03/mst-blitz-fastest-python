import os


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        nums = list(map(int, f.read().split()))
    n = nums[0]
    m = nums[1]
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    edges = sorted((w << 32) | (u << 16) | v for w, u, v in zip(ws, us, vs))
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        w = e >> 32
        u = (e >> 16) & 65535
        v = e & 65535
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        ru = u
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        rv = v
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
    ans = total if taken == need else -1
    out = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out, "wb") as f:
        f.write(str(ans).encode() + b"\n")


main()
