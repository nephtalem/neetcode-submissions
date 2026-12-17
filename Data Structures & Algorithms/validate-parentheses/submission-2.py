class Solution:
    def isValid(self, s: str) -> bool:
        stack =[]
        for s in s:
            if len(stack) == 0 or s not in "}])":
                stack.append(s)
            if s in "}])":
                popped = stack.pop()
                if popped + s not in "{}, (), []":
                    return False

        
        if len(stack) == 0:
            return True
        return False
        print(stack)