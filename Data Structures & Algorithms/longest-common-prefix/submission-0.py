class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        '''
        notes:
        we can trace through the strings vertically or horizontally, checking equality along the way - o(nm) time, o(1) space
        
        for vertically checking, we can
            1. iterate through the all strings simultaneously
            2. use a pointer i to store the letter for that iteration
            3. check that stored letter for all strings, need to also check if we are still in bounds
            4. if we pass the check in the third step, then add to the return string

        not a way to do this faster than o(nm)?
        '''

        r = ""
        
        for i in range(len(strs[0])):
            for string in strs:
                if i == len(string) or strs[0][i] != string[i]:
                    return r
            r += string[i]

        return r