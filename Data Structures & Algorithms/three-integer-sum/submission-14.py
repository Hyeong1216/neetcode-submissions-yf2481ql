class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # nums = [-4, -1, -1, 0, 1, 2]
        res = []
        nums = sorted(nums)
        for i in range(len(nums)-2):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            n1 = nums[i]
            l, r = i+1, len(nums)-1

            while l < r:
                n2, n3 = nums[l], nums[r]
                curr = n1 + n2 + n3
                
                if curr < 0:
                    l += 1
                elif curr > 0:
                    r -= 1
                else:
                    res.append([n1, n2, n3])
                    while l < r and nums[l] == nums[l+1]:
                        l += 1
                    while l < r and nums[r] == nums[r-1]:
                        r -= 1
                    l += 1
                    r -= 1

        return res

        