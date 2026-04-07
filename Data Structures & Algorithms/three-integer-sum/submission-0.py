class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []
        for i in range(len(nums)):
            if nums[i] > 0:
                break
            if i > 0 and nums[i] == nums[i - 1]: 
                continue 

            pairs = self.twoSum(nums[i+1:], -nums[i])
            for pair in pairs:
                result.append([nums[i]] + pair)
        return result

    def twoSum(self, nums,  target): 
        pairs = []
        left = 0 
        right = len(nums) - 1

        while left < right: 
            sum = nums[left] + nums[right]
            
            if sum == target:
                pairs.append([nums[left], nums[right]])
                
                while left < right and nums[left] == nums[left - 1]: 
                    left += 1
                while left < right and nums[right]  == nums[right - 1]:
                    right -= 1

                left +=1 
                right -= 1
            elif sum < target: 
                left += 1
            else: 
                right -= 1
        return pairs
        