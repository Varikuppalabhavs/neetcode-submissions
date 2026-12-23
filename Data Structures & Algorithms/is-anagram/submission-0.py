class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        for ch in s,t:
            if sorted(s)==sorted(t):
                return True
            return False