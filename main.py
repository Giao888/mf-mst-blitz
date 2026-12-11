import os


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        nums = list(map(int, f.read().split()))
    n, m = nums[0], nums[1]
    if n == 1:
        ans = 0
    elif m == 0:
        ans = -1
    else:
        edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
        edges.sort(key=lambda e: e[0])
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        for w, u, v in edges:
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            ru = u
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            if ru != v:
                if size[ru] < size[v]:
                    ru, v = v, ru
                parent[v] = ru
                size[ru] += size[v]
                total += w
                taken += 1
                if taken == n - 1:
                    break
        ans = total if taken == n - 1 else -1
    with open("/output/" + name.replace(".in", ".out"), "w") as f:
        f.write(str(ans) + "\n")


main()
