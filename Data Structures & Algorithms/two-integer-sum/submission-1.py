class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        data = {}
        for i in range(len(nums)):
            b = target - nums[i]
            if b in data:
                return [data[b], i]
            data[nums[i]] = i
          