class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        f = {}
        g ={}
        for i in s:
            f[i]=f.get(i,0)+1
        for j in t:
            g[j]=g.get(j,0)+1
        return f == g
        
        



        