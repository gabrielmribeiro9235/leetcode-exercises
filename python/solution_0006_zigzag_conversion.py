class Solution:
    def convert(self, s: str, numRows: int) -> str:
        group_size = numRows + max(0, numRows - 2)
        result = ""

        for i in range(numRows):
            j = 0
            while i + group_size * j < len(s):
                result += s[i + group_size * j]

                j += 1

                if i != 0 and i != numRows - 1 and group_size * j - i < len(s):
                    result += s[group_size * j - i]

        return result
