class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        letter = {}

        # Count frequencies for s
        for x in s:
            letter[x] = letter.get(x, 0) + 1

        # Decrement frequencies for t
        for x in t:
            if x not in letter:
                return False
            letter[x] -= 1

        # Verify all counts reached 0
        for count in letter.values():
            if count != 0:
                return False

        return True