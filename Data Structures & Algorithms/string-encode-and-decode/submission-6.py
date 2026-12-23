class Solution:
    def encode(self, strs: List[str]) -> str:
        output = ""
        for s in strs:
            output += str(len(s)) + "#" + s
        return output


    def decode(self, s: str) -> List[str]:
        output = []
        string = ""
        p1 = 0
        
        while p1 < len(s):
            p2 = p1

            while s[p2] != "#":
                p2+=1
            length = int(s[p1:p2])
            p1 = p2
            if s[p1] == "#":
                p1 += 1
                while length != 0:
                    string = string + s[p1]
                    length -= 1
                    p1 += 1
            output.append(string)
            string = ""







        return output