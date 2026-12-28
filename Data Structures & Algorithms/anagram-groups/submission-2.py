class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mp = defaultdict(list)

        for i in strs:
            curr = "".join(sorted(i))
            mp[curr].append(i)
        
        return list(mp.values())