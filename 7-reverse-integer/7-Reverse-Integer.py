class Solution:
    def reverse(self, x: int) -> int:
        s = str(abs(x))[::-1]
        limit = "2147483648" if x < 0 else "2147483647"
        if s.zfill(10) > limit:
            return 0
        return -int(s) if x < 0 else int(s)