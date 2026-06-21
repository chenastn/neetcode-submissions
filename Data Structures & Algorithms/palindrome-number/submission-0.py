class Solution:
    def isPalindrome(self, x: int) -> bool:
        '''
        notes:
        notice that negative numbers cannot be palindromes

        solution ideas:
        - can convert x to a string and use iteration
            - o(n) time
            - o(n) space
        - can reverse the number by appending the ones digit and dividing some copy of x repeatedly
            - o(n) time
            - o(1) space
            ex:
                x = 10101 --> rev = 1, x = 1010 --> rev = 10, x = 101 --> rev = 101, x = 10 --> rev = 1010, x = 1 --> rev = 10101, x = 0
                x = 1 --> rev = 1, x = 0
        '''
        if x < 0:
            return False

        rev = 0
        num = x

        while num:
            rev *= 10
            rev += num % 10
            num //= 10

        return rev == x