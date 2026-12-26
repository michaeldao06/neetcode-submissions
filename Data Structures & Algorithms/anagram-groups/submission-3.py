class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for s in strs:
            key = "".join(sorted(s))
            if key not in groups:
                groups[key] = groups.get(key,[]) + [s]
            else:
                groups[key] += [s]
        return list(groups.values())
        
            

        