class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            currlen = len(s)
            res = res + str(currlen) + "#" + s
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            j = i
            while s[i] != "#":
                i += 1
            currlen = int(s[j:i])
            i += 1
            res.append(s[i:i+currlen])
            i += currlen
        
        return res


