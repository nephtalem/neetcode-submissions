class Solution:
    def isPalindrome(self, s: str) -> bool:
        s_cleaned =""
        for char in s:
            if char.isalnum():
                s_cleaned += char.lower()
        
        if s_cleaned == s_cleaned[::-1]:
            return True
        return False