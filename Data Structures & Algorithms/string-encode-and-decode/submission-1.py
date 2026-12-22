class Solution:
    def encode(self, strs: List[str]) -> str:
        output = ""
        for s in strs:
            print(s)
            output += s
            output += "🫩"
        return output


    def decode(self, s: str) -> List[str]:
        output = []
        string = ""
        for c in s:
            if c == "🫩":
                output.append(string)
                string = ""
            else:
                string += c
        return output