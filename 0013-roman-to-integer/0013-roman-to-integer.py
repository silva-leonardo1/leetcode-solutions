class Solution:
    def romanToInt(self, s: str) -> int:
        roman = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000
        }

        total = 0
        last = float("inf")
        for ch in s:
            if last < roman[ch]:
                total -= last
                total += roman[ch] - last
                last = roman[ch]
                continue
            total += roman[ch]
            last = roman[ch]
        return total