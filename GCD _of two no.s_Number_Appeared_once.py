#GCD of two no.s
class Solution:
    def gcd(self, a, b):
        while b:
            a, b = b, a % b
        return a
#No. That appeared once
class Solution:
    def search(self, arr, n):
        result = 0
        for num in arr:
            result ^= num
        return result
