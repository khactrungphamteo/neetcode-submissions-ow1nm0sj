class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_len = 0
        left = right = 0
        prev_indexes = {}

        while right < len(s):
            if (s[right] in prev_indexes) and prev_indexes[s[right]] >= left:
                left = prev_indexes[s[right]] + 1

            prev_indexes[s[right]] = right
            max_len = max(max_len, right - left + 1)
            right += 1

        return max_len

