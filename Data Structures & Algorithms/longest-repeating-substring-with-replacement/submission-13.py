class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}          # how many times each letter is in the window
        left = 0
        length = 0
        for right in range(len(s)):
            count[s[right]] = count.get(s[right], 0) + 1      # add new letter

            while (right - left + 1) - max(count.values()) > k:   # too many replacements?
                count[s[left]] -= 1                               # remove letter at front
                left += 1

            length = max(length, right - left + 1)
        return length