class Solution:
    def intersection(self, nums: List[List[int]]) -> List[int]:
        count = {}
        for arr in nums:
            for num in arr:
                count[num] = count.get(num, 0) + 1
        n = len(nums)
        return sorted([num for num, c in count.items() if c == n])