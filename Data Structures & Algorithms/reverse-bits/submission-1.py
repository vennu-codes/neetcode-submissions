class Solution:
    def reverseBits(self, n: int) -> int:
        m = 0
        for i in range(32):
            cbit = (n >> i) & 1
            m |= (cbit << (31-i)) 
        
        return m

            

        