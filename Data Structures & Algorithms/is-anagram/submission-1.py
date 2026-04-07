class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        mapS = {}
        mapT = {}

        for char in s: 
            if char not in mapS:
                mapS[char] = 1
            else: 
                mapS[char] += 1

        for char in t: 
            if char not in mapT: 
                mapT[char] = 1
            else: 
                mapT[char] += 1
        
        for key in mapS.keys(): 
            if mapS[key] != mapT.get(key, 0):
                return False
        
        return True

        