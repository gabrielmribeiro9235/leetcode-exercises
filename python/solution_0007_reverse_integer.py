class Solution:
    def reverse(self, x: int) -> int:
        minimum = -(2 ** 31)
        maximum = 2 ** 31 - 1

        n = x if x >= 0 else -x
        result = 0
        while n > 0:
            if x >= 0 and result > (maximum - n % 10) / 10:
                return 0
            if x < 0 and result > (-minimum - n % 10) / 10:
                return 0
            result = result * 10 + n % 10
            n //= 10

        if x < 0:
            return -1 * result
        
        return result
