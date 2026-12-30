class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        res = [x for x, am in Counter(arr).items() if am == 1]
        return res[k - 1] if k <= len(res) else ""
        