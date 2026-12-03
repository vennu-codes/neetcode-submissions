class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        array_sum = 0
        n = len(nums)

        expected_sum = n * (n+1) // 2

        for k in nums:
            array_sum += k
        
        return expected_sum - array_sum

        