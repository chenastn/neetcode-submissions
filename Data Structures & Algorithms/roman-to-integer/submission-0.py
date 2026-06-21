class Solution:
    def romanToInt(self, s: str) -> int:
        '''
        notes:
        storing the numeral values in amap allows for o(1) access
        can we iterate through the string, looking at if the current numeral is less than the next,
        if so, this indicates subtraction
        otherwise we can simply add the given numerals
        '''
        romans = {
            "I":1, "V":5, "X":10, "L":50, "C":100, "D":500, "M":1000
        }

        r = 0
        for i in range(len(s)):
            if i + 1 < len(s) and romans[s[i]] < romans[s[i + 1]]:
                r -= romans[s[i]]
            else:
                r += romans[s[i]]

        return r