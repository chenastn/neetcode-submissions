class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        '''
        notes:
        we are guaranteed for there to be enough space in nums1 for nums2 to be inserted. 
        intial thoughts are to make a new array and iterate through both arrays adding them to the new array by increasing value
        then we can change the nums1 array to equal the new array --> this is o(n) time and o(n) space

        optimize:
        we can just shift the values of nums1 in-place, this requires us to merge the lists in reverse order
        we can take the last number indices n and m and compare their magnitudes.
        if nums1[m] > nums2[n], then we can replace the last index of nums1 with nums1[m]
        if nums1[m] <= nums2[n], then we can replace the last index of nums1 with nums2[n]

        we must also take into consideration the edge case where n is not fully empty, this happens when the last index of
        nums2 is less than the last index of nums1
        '''
        last_idx = n + m - 1

        while m > 0 and n > 0:
            if nums1[m - 1] > nums2[n - 1]:
                nums1[last_idx] = nums1[m - 1]
                m -= 1
            else:
                nums1[last_idx] = nums2[n - 1]
                n -= 1
            last_idx -= 1

        while n > 0:
            nums1[last_idx] = nums2[n - 1]
            n -= 1
            last_idx -= 1
        