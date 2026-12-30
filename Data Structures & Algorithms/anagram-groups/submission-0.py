import copy
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = dict()
        res = []
        size = 0
        for s in strs:
            curr_sorted = sorted(s)
            curr_sorted = str(curr_sorted)
            if curr_sorted in d:
                res[d[curr_sorted]].append(s)
            else:
                res.append([s])
                d[curr_sorted] = size
                size += 1
        
        return res



            