class Solution:
    def frequencySort(self, nums: List[int]) -> List[int]:
        freq = {}
        for num in nums:
            if num not in freq:
                freq[num] = 1
            else:
                freq[num] += 1
        n = len(nums)
        for i in range(n):
            for j in range(i+1):
                if freq[nums[i]] < freq[nums[j]]:
                    nums[i] , nums[j] = nums[j] , nums[i]
                elif freq[nums[i]] == freq[nums[j]]:
                    if nums[j] < nums[i]:
                        nums[i] , nums[j] = nums[j] , nums[i]
        return nums

        