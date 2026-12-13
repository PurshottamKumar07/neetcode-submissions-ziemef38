class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        ans=defaultdict(list)

        for i in strs:
            temp=tuple(sorted(i))
            ans[temp].append(i)
        
        return list(ans.values())