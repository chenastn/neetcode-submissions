class Solution:
    def canPermutePalindrome(self, s: str) -> bool:
        """
        notes:
        we can start by counting the frequencies of each char in the string
        all palindromes must have an even amount of each character
        with the exception of one character being odd if the number of charcters is odd
        """
        counts = collections.Counter(s)

        if not len(s) % 2: # even case
            for c in counts:
                if counts[c] % 2:
                    return False
            return True
        else:
            odds = 0
            for c in counts:
                if counts[c] % 2:
                    odds += 1
            return False if odds > 1 else True