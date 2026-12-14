class Solution:
    def isPalindrome(self, s: str) -> bool:
        chars = []

        for char in s:
            if char.isalnum():
                chars.append(char.lower())
        
        s_cleaned = "".join(chars)
        
        return s_cleaned == s_cleaned[::-1]
        