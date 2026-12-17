class MinStack:

    def __init__(self):
        self.minStack = []

    def push(self, val: int) -> None:
        if len(self.minStack) == 0:
            currentMin = val
        else:
            currentMin = min(val, self.minStack[-1][1])
        self.minStack.append((val, currentMin))
        return None

    def pop(self) -> None:
        self.minStack.pop()
        return None

    def top(self) -> int:
        return self.minStack[-1][0]

    def getMin(self) -> int:
        return self.minStack[-1][1]
