class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)
        pair = []

        for i in range(n):
            for j in range(i + 1, n):
                if nums[i] + nums[j] == target: 
                    pair = [i, j]

        return pair
