class Solution:
    def isValid(self, s: str) -> bool:
        '''
        notes:
        we can iterate down the string, storing the grouping opener in a stack to preserve ordering
        once we reach the corresponding grouping closer, we can check if the opener is in the map,
        if it is, then we can pop the opener off the stack since its closer corresponds in the correct order

        notice that at the end, if any mistakes were made then our stack will not be empty
        '''
        stack = []
        pairs = {
            ")":"(", "]":"[", "}":"{"
        }

        for c in s:
            if c in pairs:
                if stack and stack[-1] == pairs[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)

        return True if not stack else False
