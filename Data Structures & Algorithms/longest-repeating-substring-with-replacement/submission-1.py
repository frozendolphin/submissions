class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        L, maxf = 0, 0
        count = {}

        for R in range(len(s)):
            count[s[R]] = 1 + count.get(s[R], 0)
            maxf = max(maxf, count[s[R]])

            if (R - L + 1) - maxf > k:
                count[s[L]] -= 1
                L += 1

        return len(s) - L