class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        alphabet = [0] * 26
        for ch in s:
            alphabet[ord(ch.lower()) - ord('a')] += 1
        
        for ch in t:
            alphabet[ord(ch.lower()) - ord('a')] -= 1
        
        for i in range(len(alphabet)):
            if alphabet[i] != 0:
                return False

        return True
        