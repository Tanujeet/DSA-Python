class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        last = {}
        total = 0

        for i, ch in enumerate(s):
            p = last.get(ch, -1)
            starts = i - p
            ends = n - i
            total += starts * ends
            last[ch] = i

        return total