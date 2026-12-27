class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""
        sizes,res=[],[]
        for i in strs:
            sizes.append(len(i))
        for j in sizes:
            res.append(str(j))
            res.append(",")
        res.append("#")
        res.extend(strs)
        return "".join(res)
    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        sizes,res,i=[],[],0
        while s[i]!="#":
            j=i
            while s[j]!=",":
                j+=1
            sizes.append(int(s[i:j]))
            i=j+1
        i+=1
        for z in sizes:
            res.append(s[i:i+z])
            i+=z
        return res