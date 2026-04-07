class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)
        nums_map = {}

        for i, num in enumerate(nums): 
            complement = target - num 
            if complement in nums_map: 
                return [nums_map[complement], i]
            else: 
                nums_map[num] = i

        return []

