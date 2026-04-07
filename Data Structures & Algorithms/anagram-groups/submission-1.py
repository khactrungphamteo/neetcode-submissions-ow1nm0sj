class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = {}
        group_anagrams = []

        for str in strs: 
            count = [0]*26
            for char in str:
                count[ord(char) - ord('a')] += 1
            if tuple(count) not in result: 
                result[tuple(count)] = [str]
            else: 
                result[tuple(count)].append(str)

        for value in result.values(): 
            group_anagrams.append(value)
        
        return group_anagrams
