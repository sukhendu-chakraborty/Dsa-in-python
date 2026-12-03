class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        f = {}
        for i in strs:
            key = "".join(sorted(i))
            if key in f:
                f[key].append(i)
            else:
                f[key]=[i]
        return list(f.values())



            

        