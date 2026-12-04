class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        sd = sorted(d, key=d.get, reverse=True)
        return sd[:k]
