import os

d = os.getenv('MAKEFUN_INPUT_DIR', '/input')
o = os.getenv('MAKEFUN_OUTPUT_DIR', '/output')
f = d + '/' + os.listdir(d)[0]
a = list(map(int, open(f, 'rb').read().split()))
n, m = a[0], a[1]
ans = -1
if n == 1:
    ans = 0
elif m >= n - 1:
    edges = sorted(zip(a[4::3], a[2::3], a[3::3]))
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                ans = total
                break
open(o + '/' + os.path.basename(f)[:-3] + '.out', 'w').write(str(ans))
