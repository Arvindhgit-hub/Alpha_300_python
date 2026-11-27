class Solution(object):
    def rearrangeCharacters(self, s, target):
        s_count = Counter(s)
        target_count = Counter(target)
        max_copies = float("inf")
        for char , needed in target_count.items():
            max_copies = min(max_copies,s_count[char] // needed)
        return 0 if max_copies == float("inf") else max_copies    