class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = {}
        max_len = 0
        highest_freq = 1
        left = right = 0

        while right < len(s): 
            if s[right] not in freq: 
                freq[s[right]] = 1
            else: 
                freq[s[right]] += 1

            # process current window
            window_len = right - left + 1
            highest_freq = max(highest_freq, freq[s[right]])
            num_chars_to_replace = window_len - highest_freq

            if num_chars_to_replace > k: 
                if s[left] in freq: 
                    freq[s[left]] -= 1
                left += 1
            
            max_len = right - left + 1
            right += 1
        
        return max_len