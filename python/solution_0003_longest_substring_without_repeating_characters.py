class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        result = 0

        for i in range(len(s)):
            substring = ""

            for j in range(i, len(s)):
                if s[j] in substring:
                    break

                substring += s[j]

            result = max(len(substring), result)

        return result
