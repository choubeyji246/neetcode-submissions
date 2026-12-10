class Solution:
    def isPalindrome(self, s: str) -> bool:
        newstr = "".join(char for char in s if char.isalnum()).lower()
        if newstr[::1] == newstr[::-1]:
            return True
        return False
        