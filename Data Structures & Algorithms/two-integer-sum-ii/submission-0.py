class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        n = len(numbers)
        pair = []
        left = 0
        right = n - 1

        while left < right: 
            current_sum = numbers[left] + numbers[right]

            if current_sum == target: 
                pair = [left + 1, right + 1]
                break
            elif current_sum < target: 
                left += 1
            else: 
                right -= 1
        
        return pair