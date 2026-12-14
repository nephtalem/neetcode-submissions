class Solution:
    def isPalindrome(self, s: str) -> bool:
        # O(n**2) time complexity and O(n) space complexity
        # chars = []
        # for char in s:
        #     if char.isalnum():
        #         chars.append(char.lower()) 
        # s_cleaned = "".join(chars)
        # return s_cleaned == s_cleaned[::-1]

        # optimized solution
        l=0
        r=len(s) - 1
        palindrom = True
        

        while l < r:
            if not s[l].isalnum():
                l+=1
                continue
            if not s[r].isalnum():
                r-=1
                continue
           
            if s[l].lower() != s[r].lower():
                palindrom = False
            l+=1
            r-=1
        
        return palindrom
                
        