class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # go over num in nums
        # get difference from target to current num
        # Check if that is already in the map that has key and value pair of element:index
        # return if true or iterate until you find the answer since one pair is guaranteed
        Map = {}
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in Map:
                return [Map.get(diff), i]
            else:
                Map[nums[i]] = i
        
