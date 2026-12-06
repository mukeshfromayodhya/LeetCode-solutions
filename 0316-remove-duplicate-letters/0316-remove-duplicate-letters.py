class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        last_index = {}
        stack = []
        seen = set()
        for i in range(len(s)):
            last_index[s[i]] = i
        for i, char in enumerate(s):
            if char not in seen:
                while stack and char < stack[-1] and last_index[stack[-1]] > i:
                    i1 = stack.pop()
                    seen.remove(i1)
                stack.append(char)
                seen.add(char)
        return "".join(stack)


