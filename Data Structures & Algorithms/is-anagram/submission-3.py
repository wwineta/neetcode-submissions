class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) == len(t):
            read = set(s)
            for char in read:
                if t.count(char) != s.count(char):
                    return False
            return True
        return False