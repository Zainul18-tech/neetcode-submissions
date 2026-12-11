class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq_s = {}
        freq_t = {}

        for i in range(len(s)):
            freq_s[s[i]] = freq_s.get(s[i] , 0) + 1

        for j in range(len(t)):
            freq_t[t[j]] = freq_t.get(t[j] , 0) + 1

        return freq_s == freq_t

