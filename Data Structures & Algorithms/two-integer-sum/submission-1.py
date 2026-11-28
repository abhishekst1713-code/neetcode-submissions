class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        count={}

        for i in range(len(nums)):
            remain=target-nums[i]

            if remain in count:
                return [count[remain],i]
            
            count[nums[i]]=i