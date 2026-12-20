class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        curr = 0
        max_con = 0
        for i in nums:
            if i == 1:
                curr += 1
                max_con = max(curr, max_con)
            else:
                curr = 0
        
        return max_con

