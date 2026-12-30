class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = dict()
        seen = set()
        for n in nums:
            if n in seen:
                count[n] += 1
            else:
                count[n] = 1
                seen.add(n)
        
        sorted_desc = sorted(count.items(), key=lambda item: item[1], reverse=True)

        res = []
        for i in range(k):
            res.append(sorted_desc[i][0])
        
        return res