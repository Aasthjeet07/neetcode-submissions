class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mpp = {}
        for i, num in enumerate(nums):
            x = target - num
            if x in mpp:
                return [mpp[x], i]
            mpp[num] = i
        

        
                 

