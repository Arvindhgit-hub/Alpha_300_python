class Solution(object):
    def smallestSubsequence(self, s, k, letter, repetition):
        stack = []
        remaining_target = s.count(letter)
        target_in_stack = 0
        n = len(s)
        for i ,ch in enumerate(s):
            remaining_total = n - i
            while (
                stack
                and stack[-1] > ch
                and len(stack) - 1 + remaining_total >= k
                and (
                    stack[-1] != letter
                    or target_in_stack - 1 + remaining_target >= repetition
                )
            ):
                popped = stack.pop()
                if popped == letter:
                    target_in_stack -= 1
            needed_target = repetition - target_in_stack - (1 if ch == letter else 0)
            if len(stack) + max(0, needed_target) < k:
                stack.append(ch)
                if ch == letter:
                    target_in_stack += 1
            if ch == letter:
                remaining_target -= 1
        return "".join(stack) 