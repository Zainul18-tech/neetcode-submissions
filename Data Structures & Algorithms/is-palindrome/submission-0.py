class Solution:
    def isPalindrome(self, s: str) -> bool:
        string = ''
        for i in s:
            if s.isalnum():
                string += s.lower()
        return string == string[::-1]