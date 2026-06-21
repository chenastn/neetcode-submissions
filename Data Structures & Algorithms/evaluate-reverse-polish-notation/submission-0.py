class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        """
        notes:
        we can add elements to a stack and pop then off the stack depending
        on different operations we are given as tokens
        """
        stack = []

        for token in tokens:
            if token == "+":
                stack.append(stack.pop() + stack.pop())
            elif token == "-":
                a, b = stack.pop(), stack.pop()
                stack.append(b - a)
            elif token == "*":
                stack.append(stack.pop() * stack.pop())
            elif token == "/":
                a, b = stack.pop(), stack.pop()
                stack.append(int(float(b) / a))
            else:
                stack.append(int(token))
        
        return stack[0]