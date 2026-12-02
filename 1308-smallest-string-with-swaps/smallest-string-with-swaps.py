class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        par = list(range(n))

        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x

        for a, b in pairs:
            ra = find(a)
            rb = find(b)
            if ra != rb:
                par[ra] = rb

        idx = [[] for _ in range(n)]
        for i in range(n):
            idx[find(i)].append(i)

        res = list(s)
        for g in idx:
            if len(g) > 1:
                chars = sorted([s[i] for i in g])
                for i, ch in zip(g, chars):
                    res[i] = ch
        return ''.join(res)        