class Solution:
    def myAtoi(self, s: str) -> int:
        if len(s) == 0:
            return 0

        i = 0
        size = len(s)

        INT_MAX = 2 ** 31 - 1
        INT_MIN = -(2 ** 31)

        while i < size and s[i] == " ":
            i += 1
        
        if i == size:
            return 0
        
        sign = 1
        if s[i] == "-":
            sign = -1
            i += 1
        elif s[i] == "+":
            i += 1
        
        result = 0
        while i < size:
            if not s[i].isdigit():
                return result * sign

            digit = int(s[i])
            if sign == 1 and result > (INT_MAX - digit) / 10:
                return INT_MAX
            elif sign == -1 and -result < (INT_MIN + digit) / 10:
                return INT_MIN
            
            result = result * 10 + digit
            i += 1
        
        return result * sign
