class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        finalset = set()
        left = 0
        length = 0
        for right in range(len(s)):
            while s[right] in finalset:   
                finalset.remove(s[left])
                left += 1
            finalset.add(s[right])
            length = max(length, right - left + 1)
        return length

        