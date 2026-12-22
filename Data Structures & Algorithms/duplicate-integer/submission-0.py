class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        A=set(nums)
        if len(nums) == len(A) :
            return False
        else:
            return True
        