class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []


        def generate(subset, i):
            if i >= len(nums):
                res.append(subset.copy())
                return 

            subset.append(nums[i])
            generate(subset, i + 1)
            subset.pop()
            generate(subset, i + 1)
        
        generate([], 0)
        return res