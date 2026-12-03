class Solution:
    def reverseBits(self, n: int) -> int:
        j = 31
        m = 0
        for i in range(32):
            cbit = (n >> i) & 1
            m |= (cbit << j) 
            j -= 1
        
        return m

            

        