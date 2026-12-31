class MinStack:

    def __init__(self):
        self.stack = []
        self.m = None
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.m is None:
            self.m = val
        else:
            if val < self.m:
                self.m = val

        

    def pop(self) -> None:
        self.stack.pop()
        if self.stack == []:
            self.m = None
        else:
            self.m = min(self.stack)
        

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.m
        
