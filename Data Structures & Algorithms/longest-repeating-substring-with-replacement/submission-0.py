class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """
        notes:
        we can start with two pointers as our bounds. within these bounds we can check if our 
        current bound size - the most frequent character is less than or equal to k

        we can keep track of character frequencies by adding our right value to a frequency map as we expand our window

        we can check this for every window, shifting the right of our window each time

        once we fail this check, we shrink our window by incrementing our left bound to check all windows
        """
        count = {}
        longest = 0

        l = 0
        for r in range(len(s)):
            count[s[r]] = 1 + count.get(s[r], 0)

            while (r - l + 1) - max(count.values()) > k:
                count[s[l]] -= 1
                l += 1

            longest = max(longest, r - l + 1)

        return longest