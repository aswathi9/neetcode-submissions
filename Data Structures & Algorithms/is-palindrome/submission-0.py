class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.lower()
        s1=""
        for char in s:
            if char.isalnum():
                s1+=char            
        return s1==s1[::-1]