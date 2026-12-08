class Solution:
    def reverseString(self, s: List[str]) -> None:
        i = 0
        j = len(s) - 1

        for i in range(len(s)):
            if i < j:
                s[i] , s[j] = s[j] , s[i]
            j -= 1
        