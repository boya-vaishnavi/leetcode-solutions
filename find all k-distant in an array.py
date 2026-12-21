class Solution:
    def findKDistantIndices(self, nums, key, k):
        result = []

        for i in range(len(nums)):
            for j in range(len(nums)):
                if nums[j] == key and abs(i - j) <= k:
                    result.append(i)
                    break

        return result
