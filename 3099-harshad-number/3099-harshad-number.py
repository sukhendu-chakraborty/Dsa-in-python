class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
        dig = [int(d) for d in str(x)]
        k = sum(dig)
        return k if x%k==0 else -1
        