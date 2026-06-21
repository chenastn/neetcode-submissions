class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        """
        notes:
        initial thoughts are any basic sorting algorithm
        brute force ideas are bubble sort, selection sort, insertion sort, etc.
        more efficient ideas are more advanced sorting algorithms like quick sort, heap sort

        we can use the fact that we only have 3 possible values (0, 1, 2) in our array
        this means we can simply count the number of 0's, 1's, and 2's in the array
        then overwrite the input nums to reflect this
        """
        counts = Counter(nums)
        print(counts)
        
        index = 0
        for color in range(len(nums)):
            for _ in range(counts[color]):
                nums[index] = color
                index += 1
            
        
        