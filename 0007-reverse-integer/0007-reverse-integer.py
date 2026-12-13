class Solution:
    def reverse(self, x):
        sign = -1 if x < 0 else 1

        s = str(abs(x))[::-1]

        limit = "2147483648" if sign == -1 else "2147483647"

        if len(s) > len(limit) or (len(s) == len(limit) and s > limit):
            return 0

        return sign * int(s)