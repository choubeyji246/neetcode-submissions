class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        sorted_lst = sorted(set(nums))
        curr = 1
        best = 1

        for i in range(len(sorted_lst) - 1):
            if sorted_lst[i + 1] - sorted_lst[i] == 1:
                curr += 1
                best = max(best, curr)
            else:
                curr = 1

        return best