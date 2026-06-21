class Solution:
    def isPalindrome(self, s: str) -> bool:
        """
        notes:
        we can simply use two pointers, checking if the value we are looking at is alphanumeric,
        and iterate towards the middle of the string checking if our left value is equal to the right value
        be sure to check for letter case by simply converting everything to upper or lower
        """
        l, r = 0, len(s) - 1

        while l < r:
            while l < r and not self.alphaNum(s[l]):
                l += 1
            while l < r and not self.alphaNum(s[r]):
                r -= 1
            if s[l].lower() != s[r].lower(): return False
            l, r = l + 1, r - 1

        return True

    def alphaNum(self, c):
        return (ord('A') <= ord(c) <= ord("Z") or
                ord('a') <= ord(c) <= ord("z") or
                ord('0') <= ord(c) <= ord("9"))
        
        
        
        