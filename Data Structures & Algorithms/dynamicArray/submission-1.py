class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.length = 0
        self.arraylist = [0] * self.capacity

    def get(self, i: int) -> int:
        return self.arraylist[i]

    def set(self, i: int, n: int) -> None:
        self.arraylist[i] = n

    def pushback(self, n: int) -> None:
        if self.length == self.capacity:
            self.resize()

        self.arraylist[self.length] = n
        self.length += 1

    def popback(self) -> int:
        if self.length > 0:
            self.length -= 1
            return self.arraylist[self.length]

    def resize(self) -> None:
        self.capacity *= 2
        new_arraylist = [0] * self.capacity

        for i in range(self.length):
            new_arraylist[i] = self.arraylist[i]

        self.arraylist = new_arraylist

    def getSize(self) -> int:
        return self.length
    
    def getCapacity(self) -> int:
        return self.capacity