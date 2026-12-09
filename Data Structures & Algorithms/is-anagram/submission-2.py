class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq_s = {}
        freq_t = {}

        for i in range(len(s)):
            if s[i] not in freq_s:
                freq_s[s[i]] = 1
            else:
                freq_s[s[i]] +=1

        for j in range(len(t)):
            if t[j] not in freq_t:
                freq_t[t[j]] = 1
            else:
                freq_t[t[j]] += 1
        
        return freq_s == freq_t