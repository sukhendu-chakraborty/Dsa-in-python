import math
class Solution:
    def checkPerfectNumber(self, n: int) -> bool:
        if n == 1:
            return False
        divisors = [1]
        for i in range(2, math.isqrt(n) + 1):
            if n % i == 0:
                divisors.append(i)
                pair = n // i
                if pair != i:
                    divisors.append(pair)
        return sum(divisors)==n
        