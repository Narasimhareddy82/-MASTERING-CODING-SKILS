class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()

        while n != 1:
            if n in seen:
                return False
            seen.add(n)

            k = str(abs(n))
            total = 0
            for i in range(len(k)):
                total += int(k[i]) * int(k[i])
            n = total

        return True


if __name__ == "__main__":
    sol = Solution()

    test_cases = [
        (19, True),
        (2, False),
        (1, True),
        (7, True),
        (4, False),
        (100, True),
        (1111111, True),
        (20, False),
        (10, True),
        (2147483647, False),
    ]

    for n, expected in test_cases:
        print(sol.isHappy(n) == expected)
