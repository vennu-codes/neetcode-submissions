class Solution:
    def countBits_brute_force(self, n: int) -> List[int]:
        def numBits(n: int):
            ans = 0
            while n:
                ans += 1
                n = n & (n-1)
            return ans

        l = []
        for i in range(n+1):
            l.append(numBits(i))
        
        return l

    def countBits(self, n: int) -> List[int]:
        dp = [0]*(n+1)

        for i in range(1, n+1):
            dp[i] = dp[i>>1] + (i&1)
        
        return dp

        