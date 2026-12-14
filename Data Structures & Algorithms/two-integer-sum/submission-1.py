class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            targetfind = target - nums[i]
            for j in range(len(nums)):
                if(targetfind == nums[j] and i!=j):
                    l =[i,j]
                    return(l)