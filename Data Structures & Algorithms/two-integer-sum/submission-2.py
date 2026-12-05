class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map={}
        res=[]
        for i in range(len(nums)):
            diff=target-nums[i]
            if diff in map:
                res=[map[diff],i]
                break
            else:
                map[nums[i]]=i
        return res
            
            
