class Solution:
    def reverseParentheses(self, s: str) -> str:
        stack = []
        for char in s:
            if char == ")":
                curr = stack.pop()
                string = ""
                while curr != "(":
                    string+=curr
                    curr = stack.pop()
                for c in string:
                    stack.append(c)
                
            else:
                stack.append(char)
        ans = ""
        for c in stack:
            ans+=c
        return ans
