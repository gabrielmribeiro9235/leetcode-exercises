class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for l in s:
            if l in "([{":
                stack.append(l)
                continue

            if (
                stack == []
                or (l == ")" and stack[-1] != "(")
                or (l == "]" and stack[-1] != "[")
                or (l == "}" and stack[-1] != "{")
            ):
                return False

            stack.pop()

        return stack == []
