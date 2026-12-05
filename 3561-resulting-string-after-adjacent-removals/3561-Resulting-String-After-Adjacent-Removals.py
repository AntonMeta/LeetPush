class Solution:
    def resultingString(self, s: str) -> str:
        # arr = list(s)
        # i=0
        # while i < len(arr):
        #     i+=1
        #     if i<len(arr) and (abs(ord(arr[i]) - ord(arr[i-1])) == 1 or abs(ord(arr[i]) - ord(arr[i-1])) == 25):
        #         arr.pop(i-1)
        #         arr.pop(i-1)
        #         i = 0
        # return "".join(arr)
        st = []
        for c in s:
            if st and abs(ord(c) - ord(st[-1])) in (1, 25):
                st.pop()
            else:
                st.append(c)
        return "".join(st)