class Solution:
    def canPermutePalindrome(self, s: str) -> bool:
        """
        notes:
        we can start by counting the frequencies of each char in the string
        palindromes cannot have more than 1 odd character frequency
        """
        counts = collections.Counter(s)

        if not len(s) % 2: # even length case
            for c in counts:
                if counts[c] % 2:
                    return False
            return True
        else: # odd length case
            odds = 0
            for c in counts:
                if counts[c] % 2:
                    odds += 1
            return False if odds > 1 else True

        """
        more syntactically concise:
        count = collections.Counter(s)
        odds = sum(c % 2 for c in count.values())
        return odds <= 1
        """