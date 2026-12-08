
class Solution:
    def minimumAverageDifference(self, nums):
        total = sum(nums)
        leftSum = 0

        minDiff = float('inf')
        ans = 0

        n = len(nums)

        for i in range(n):
            leftSum += nums[i]

            leftAvg = leftSum

            rightAvg = 0

            if i != n - 1:
                rightAvg = (total - leftSum)

            diff = abs(leftAvg - rightAvg)

            if diff < minDiff:
                minDiff = diff
                ans = i

        return ans


nums = [2, 5, 3, 9, 5, 3]

obj = Solution()
print(obj.minimumAverageDifference(nums))
