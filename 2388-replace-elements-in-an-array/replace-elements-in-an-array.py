class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        mp={}
        for i in range(len(nums)):
            mp[nums[i]] = i
        for old, new in operations:
            index=mp[old]
            nums[index]=new
            del mp[old]

            mp[new] = index
        return nums