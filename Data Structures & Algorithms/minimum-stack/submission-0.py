class MinStack:
    """
    notes:
    design problem, we know that push, pop, peek (top) and init are going to be in o(1) time by default

    our issue is the getMin(), brute force approach is to iterate through the stack to get the minimum value

    hint is to consider each element in the stack to have a corresponding minimum value, as we add values we
    can maintain a minimum value along with its new added value, keeping track of this minimum
    """

    def __init__(self):
        self.stack = []
        self.mins = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        self.mins.append(min(val, self.mins[-1] if self.mins else val))

    def pop(self) -> None:
        self.stack.pop()
        self.mins.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.mins[-1]
