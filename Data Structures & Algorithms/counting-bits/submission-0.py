class Solution:
    def countBits(self, n: int) -> List[int]:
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


        