class Solution:
    def rob(self, nums: list[int]) -> int:
        memo = {}

        def best(i):                # most money from houses 0 to i
            if i < 0:               # no houses left
                return 0
            if i in memo:
                return memo[i]

            skip = best(i - 1)
            take = nums[i] + best(i - 2)

            memo[i] = max(skip, take)
            return memo[i]

        return best(len(nums) - 1)

