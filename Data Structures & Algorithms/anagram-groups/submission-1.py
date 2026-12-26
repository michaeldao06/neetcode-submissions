class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for s in strs:
            key = "".join(sorted(s))
            if key not in groups:
                groups[key] = groups.get(key,[]) + [s]
            else:
                groups[key] += [s]
        answer = []
        for i in groups.values():
            answer.append(i)
        return answer
        
            

        