class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        data_set = set(nums)
        res = 0
        for n in data_set:
            if n - 1 not in data_set:
                current = n
                count = 1
                while current + 1 in data_set:
                    count += 1
                    current += 1
                res = max(res, count)
        return res    


        
                    

        