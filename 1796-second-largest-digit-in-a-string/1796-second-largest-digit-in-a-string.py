class Solution:
    def secondHighest(self, s: str) -> int:
        first = sec = -1
        for ch in s:
            if ch.isdigit():
                d = int(ch)
                if d > first:
                    sec = first
                    first = d
                elif d < first and d > sec:
                    sec = d
        return sec


        