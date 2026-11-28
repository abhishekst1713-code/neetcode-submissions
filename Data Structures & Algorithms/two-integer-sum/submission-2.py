class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        new={}

        for i in range(len(nums)):
            remain=target-nums[i]

            if remain in new:
                return [new[remain],i]
            
            new[nums[i]]=i