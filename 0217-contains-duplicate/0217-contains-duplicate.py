class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        return True if(len(nums)>len(list(set(nums)))) else False 
       