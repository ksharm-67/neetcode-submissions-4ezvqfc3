class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        res, curr = "", ""
        strs.sort(key=len)

        for i in range(len(strs[0])):
            curr = strs[0][i]
            for j in range(len(strs)):
                if curr != strs[j][i]:
                    return res
            res += curr
        
        return res