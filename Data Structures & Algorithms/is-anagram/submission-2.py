class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        s_map, t_map = Counter(s), Counter(t)
        
        for i in range(len(s)):
            if s[i] not in t_map or s_map[s[i]] != t_map[s[i]]:
                return False
        for i in range(len(t)):
            if t[i] not in s_map or s_map[t[i]] != t_map[t[i]]:
                return False
            
        return True