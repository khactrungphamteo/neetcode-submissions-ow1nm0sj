class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_len = 0
        left = right = 0
        char_set = set()

        while right < len(s): 
            while s[right] in char_set: 
                char_set.remove(s[left])
                left += 1

            if s[right] not in char_set: 
                char_set.add(s[right])
            window_len = right - left + 1
            max_len = max(max_len, window_len)
            right += 1

        return max_len


