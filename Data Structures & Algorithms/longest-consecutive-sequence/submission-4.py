class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums: 
            return 0

        nums_set = set(nums)
        longest_chain = 1
        # look for chains of consecutive numbers starting from each number in the array 
        for num in nums_set: 
            current_num = num
            current_chain = 1

            # find the next consecutive number in the current chain 
            while (current_num + 1) in nums: 
                current_num += 1
                current_chain += 1
                longest_chain = max(longest_chain, current_chain)
            
        return longest_chain

