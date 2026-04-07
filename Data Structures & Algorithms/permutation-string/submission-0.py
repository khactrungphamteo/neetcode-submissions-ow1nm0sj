class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        left = right = 0
        expected_freq = [0] * 26
        window_freq = [0] * 26

        for char in s1: 
            expected_freq[ord(char) - ord('a')] += 1

        while right < len(s2): 
            window_freq[ord(s2[right]) - ord('a')] += 1
            if right - left + 1 == len(s1):
                if window_freq == expected_freq: 
                    return True
                window_freq[ord(s2[left]) - ord('a')] -= 1 
                left += 1
            right += 1

        return False