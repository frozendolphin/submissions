class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        for op in operations:
            if op == "C":
                if stack: 
                    stack.pop()
            elif op == "D":
                if stack: 
                    stack.append(2 * stack[-1])
            elif op == "+":
                if len(stack) > 1:
                    stack.append(stack[-1] + stack[-2])
            else: 
                stack.append(int(op))
        total = 0
        for num in stack:
            total += num
        return total