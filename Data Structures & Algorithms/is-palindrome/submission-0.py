class Solution:
    def isPalindrome(self, s: str) -> bool:
        newstr = "".join(char for char in s if char.isalnum()).lower()
        print(newstr[::1])
        print(newstr[::-1])
        if newstr[::1] == newstr[::-1]:
            return True
        return False
        