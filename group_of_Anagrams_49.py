class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        d = {}
        for word in strs:
            key = ''.join(sorted(word))
            if key not in d:
                d[key] = []
            d[key].append(word)
        return list(d.values())


if __name__ == "__main__":
    sol = Solution()

    test_cases = [
        ["eat", "tea", "tan", "ate", "nat", "bat"],
        [""],
        ["a"],
        ["", ""],
        ["abc", "def", "ghi"],
    ]

    for i, tc in enumerate(test_cases, 1):
        print(f"Case {i}: {sol.groupAnagrams(tc)}")