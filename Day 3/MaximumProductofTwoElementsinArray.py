class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        nums.sort()
        a=nums[-1]
        b=nums[-2]
        return(a-1)*(b-1)