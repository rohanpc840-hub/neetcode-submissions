class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        sum = nums[0]
        cursum = 0
        for num in nums:
            cursum = max(num,cursum+num)
            sum = max(sum,cursum)
        return sum

        



        



    
        