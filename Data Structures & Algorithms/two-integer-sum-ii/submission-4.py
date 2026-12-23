class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # use two pointers, left-end and right-end
        # add it together and compare it to target
        # if greater, move right ptr inward
        # if lower, move left prt inward
        # if same, return the pair
        l, r = 0, len(numbers)-1
        while l < r:
            temp = numbers[l] + numbers[r]
            if temp < target:
                l += 1
            elif target < temp:
                r -= 1
            else:
                return [l+1, r+1]
            
        