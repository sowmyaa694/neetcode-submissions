class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n=len(nums)
        dict={}
        for i,num in enumerate(nums):
            complement=target-num
            if complement not in dict:
                dict[num]=i
            else:
                return [dict[complement],i]

        