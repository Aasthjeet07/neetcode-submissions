class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        s_mpp, t_mpp = {}, {}

        for i in range(len(s)):
            s_mpp[s[i]] = s_mpp.get(s[i], 0) + 1
            t_mpp[t[i]] = t_mpp.get(t[i], 0) + 1

        return s_mpp == t_mpp











