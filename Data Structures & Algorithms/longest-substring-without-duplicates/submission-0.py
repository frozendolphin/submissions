class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        visit = set()
        L, length = 0, 0

        for R in range(len(s)):
            if s[R] not in visit: 
                visit.add(s[R])
                length = max(length, R - L + 1)
            else:
                while s[L] != s[R]:
                    visit.remove(s[L])
                    L += 1
                L += 1
        return length