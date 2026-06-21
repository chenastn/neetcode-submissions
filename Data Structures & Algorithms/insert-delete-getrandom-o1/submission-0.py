class RandomizedSet:
    """
    notes:
    in this problem we want o(1) efficiency for all methods. 
    we know that set membership in python is o(1), we can use this for insert() and remove()
    we know that lists/arrays support random access, we can use the for getRandom() and remove()

    our insert function is trivial, adding to a list or map is always o(1)

    our remove function has issues where when we remove from the middle of a list, we have to shift all
    other values which is o(n). we also cannot just have non-contiguous values because of our getRandom function
    we can counteract this by switching the last value in the array (indexed by [-1]) and the removed value, then removing
    last value in a list is o(1)
    IMPORTANT: but how do we know the index of the removed element? we use a hashmap instead of a set where we map values to indicies

    our getRandom function will just take our indicies in the list [1, n - 1], where n is the size of the list, and find a random number between that range
    we can then simply return the element at that random index. note that this requires a contiguous list

    for example: 
        
    - insert(1), we check if 1 is in our map, since its not we insert it into the set and the array
    set: {1:0}
    list: [1]

    - insert(2), we check if 2 is in our map, since its not we insert it into the set and the array
    set: {1:0, 2:1}
    list: [1, 2]

    - insert(1), we check if 1 is in our map, since it is we do not insert it into the set or the array
    set: {1:0, 2:1}
    list: [1, 2]

    - insert(3), we check if 3 is in our map, since it is we do not insert it into the set or the array
    set: {1:0, 2:1, 3:2}
    list: [1, 2, 3]

    - remove(2), we swap the index of 2 and our last index element, we can then remove the 2 and maintain that the list is contiguous
    set: {1:0, 2:1, 3:2} -> {1:0, 3:1}
    list: [1, 2, 3] -> [1, 3, 2] -> [1, 3]
    
    - getRandom(), we can use the built in function to get a range of the size of the list - 1 to get a random number in the range [1, n - 1]
    where n is the size of the list
    """

    def __init__(self):
        self.map = {}
        self.arr = []

    def insert(self, val: int) -> bool:
        if val not in self.map:
            self.map[val] = len(self.arr)
            self.arr.append(val)
            return True
        return False

    def remove(self, val: int) -> bool:
        if val in self.map:
            index = self.map[val]
            lastVal = self.arr[-1]
            self.arr[index] = lastVal
            self.arr.pop()
            self.map[lastVal] = index
            del self.map[val]
            return True
        return False

    def getRandom(self) -> int:
        return random.choice(self.arr)


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()