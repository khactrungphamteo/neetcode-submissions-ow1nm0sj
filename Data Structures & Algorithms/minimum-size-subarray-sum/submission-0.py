class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        min_len = 1000
        left = right = 0

        while right < len(nums): 
            sum_subarray = sum(nums[left : right + 1])

            while sum_subarray >= target: 
                min_len = min(min_len, right - left + 1)
                left += 1
                sum_subarray = sum(nums[left : right + 1]) 
                
            right += 1
        return min_len if min_len is not 1000 else 0
        