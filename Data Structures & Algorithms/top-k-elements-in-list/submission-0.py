class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        '''
        notes:

        brute force: sorting o(nlogn), heap o(klogn) - popping only k times

        better solution: buckets - use frequency as index and list of numbers with that frequency as value
        '''
        count = {}
        frequency = [[] for i in range(len(nums) + 1)]
        r = []


        for num in nums:
            count[num] = 1 + count.get(num, 0) # count occurrences
        
        for num, freq in count.items():
            frequency[freq].append(num)

        for i in range(len(frequency) - 1, 0, -1):
            for num in frequency[i]:
                r.append(num)
                if len(r) == k:
                    return r
