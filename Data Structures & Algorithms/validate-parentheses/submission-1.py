class Solution:
    def isValid(self, s: str) -> bool:
        maps={"}":"{","]":"[",")":"("}
        stack=[]
        for c in s:
            
            if c in maps:
                if not stack: return False
                x=stack.pop()
                if (maps[c]!=x):
                    return False
            else:
                stack.append(c)
        return not stack




        