class Solution:
    def getSum_long(self, a: int, b: int) -> int:

        MASK = 0XFFFFFFFF
        s = 0
        carry = 0 
        for i in range(32):
            abit = (a >> i) & 1
            bbit = (b >> i) & 1
            s |= (abit ^ bbit ^ carry) << i

            if abit and bbit:
                carry = 1
            elif carry and (abit or bbit):
                carry = 1
            else:
                carry = 0
        
        # if s is negetive
        if (s & (1 << 31)):
            s = ~(s ^ MASK) 

        return s

    def getSum(self, a: int, b: int) -> int:
        INT_MAX = 0x7FFFFFFF
        MASK = 0XFFFFFFFF

        while b:
            tmp = ((a & b) << 1) & MASK
            a = (a ^ b) & MASK
            b = tmp
        
        return a if a <= INT_MAX else ~(a ^ MASK)

        