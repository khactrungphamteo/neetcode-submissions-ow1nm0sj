class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_map = {}
        arr = []
        result = []

        for num in nums: 
            if num not in nums_map: 
                nums_map[num] = 1
            else: 
                nums_map[num] += 1

        for num, count in nums_map.items(): 
            arr.append([count, num])

        arr.sort(reverse=True)

        for i in range(len(arr)): 
            result.append(arr[i][1])

        return result[:k]