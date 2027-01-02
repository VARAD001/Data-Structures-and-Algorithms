class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        comp = {
            ")":"(",
            "]":"[",
            "}":"{"
        }
        for i in s:
            if i in "([{":
                stack.append(i)
            else:
                if stack and stack[-1] == comp[i]:
                    stack.pop()
                else:
                    return False
        return not stack            
            