class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def convert(s):
            res = []
            for char in s:
                if char == '#' and res:
                    res.pop()
                elif char != '#':
                    res.append(char)
            return "".join(res)

        return convert(s) == convert(t)