class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        my_dict = {}

        for i, x in enumerate(nums):
            difference = target - x
            if difference in my_dict:
                return [my_dict[difference], i]
            else:
                my_dict[x] = i
        