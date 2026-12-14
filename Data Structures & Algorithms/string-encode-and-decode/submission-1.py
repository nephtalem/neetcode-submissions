class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res = res + str(len(s)) + "#" + s
        return res
    def decode(self, s: str) -> List[str]:
        data = []
        index = 0
        while index < len(s):
            sharp = s.find("#", index)               
            length = int(s[index:sharp])            
            data.append(s[sharp + 1 : sharp + 1 + length])
            index = sharp + 1 + length     
        return data 
