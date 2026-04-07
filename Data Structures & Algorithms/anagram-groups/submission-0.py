class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = {}

        group_anagrams = []

        for str in strs: 
            sortedString = "".join(sorted(str))
            if sortedString not in result: 
                result[sortedString] = [str]
            else: 
                result[sortedString].append(str)

        for value in result.values():
            group_anagrams.append(value)

        return group_anagrams
