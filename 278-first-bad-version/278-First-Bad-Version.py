# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        start, stop = 1, n
        while start!=stop:
            if isBadVersion((stop+start)//2):
                stop = (stop+start)//2
            else:
                start = (stop+start)//2 +1
        return start