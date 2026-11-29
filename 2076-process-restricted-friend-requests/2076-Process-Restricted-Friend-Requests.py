class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        friends = [[] for _ in range(n)] 
        result = []

        def group(start):
            seen = {start}
            stack = [start]
            while stack:
                p = stack.pop()
                for f in friends[p]:
                    if f not in seen:
                        seen.add(f)
                        stack.append(f)
            return seen

        for u, v in requests:
            gu = group(u)
            if v in gu:
                result.append(True)
                continue

            gv = group(v)
            ok = True
            for x, y in restrictions:
                if (x in gu and y in gv) or (x in gv and y in gu):
                    ok = False
                    break

            if ok:
                friends[u].append(v)
                friends[v].append(u)
            result.append(ok)

        return result