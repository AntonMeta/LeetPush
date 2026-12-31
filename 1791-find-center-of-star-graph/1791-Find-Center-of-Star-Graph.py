class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        tmp1, tmp2 = edges[0]
        if tmp1 == edges[1][0] or tmp1 == edges[1][1]:
            return tmp1
        return tmp2