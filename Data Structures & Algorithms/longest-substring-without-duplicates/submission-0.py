class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        freq_s = set()

        for i in range(len(s)):
            if s[i] not in freq_s:
                freq_s.add(s[i])

        return len(freq_s)