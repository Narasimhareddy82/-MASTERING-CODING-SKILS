class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        return list(set(nums1) & set(nums2))

sol = Solution()

assert set(sol.intersection([1, 2, 2, 1], [2, 2])) == {2}
assert set(sol.intersection([4, 9, 5], [9, 4, 9, 8, 4])) == {9, 4}
assert sol.intersection([1, 2, 3], [4, 5, 6]) == []
assert sol.intersection([0, 0], [0]) == [0]

print("All tests passed!")