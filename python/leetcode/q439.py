class Solution:
    def parseTernary(self, expression: str) -> str:
        stack = []
        
        for i in range(len(expression) - 1, -1, -1):
            char = expression[i]
            
            if stack and stack[-1] == '?':
                stack.pop()             # remove '?'
                true_val = stack.pop()  # value if True
                false_val = stack.pop() # value if False
                
                if char == 'T':
                    stack.append(true_val)
                else:
                    stack.append(false_val)
            elif char != ':':
                stack.append(char)
                
        return stack[0]