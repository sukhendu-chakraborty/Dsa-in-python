class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        f ={}
        for l in range (len(nums)):
                rem = target - nums[l]
                if rem in f:
                    return [f[rem],l]
                f[nums[l]]=l
                




        