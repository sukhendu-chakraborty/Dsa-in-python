class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x<0:
            return False
        digits = [int(d) for d in str(x)]
        return digits == digits[::-1]