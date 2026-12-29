class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        # one pass
        ans = [0] * (len(nums) * 2)
        for i in range(len(nums)):
            ans[i] = ans[i + len(nums)] = nums[i]

            
        
        return ans


        # two pass
        # ans = []
        # for i in range(len(nums)):
        #     ans.append(nums[i])
        # for i in range(len(nums)):
        #     ans.append(nums[i])

        # return ans