class Solution:
    def isPalindrome(self, s: str) -> bool:
        lower_s = s.lower()
        clean_s = "".join(ch for ch in lower_s if ch.isalnum())
        if clean_s == "":
            return True
        left, right = 0, len(clean_s)-1
        while left <= right:
            if clean_s[left] != clean_s[right]:
                return False
            left += 1
            right -= 1
        
        return True
        