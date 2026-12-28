class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        i = 0
        # 0, 1, 3, 2, 2, 0, 4, 2
        # 0, 1, 3, 0, 2, 2, 4, 2
        # 0, 1, 3, 0, 4, 2, 2, 2
        while i < len(nums):
            if nums[i] == val:
                for x in range(i + 1, len(nums)):
                    if nums[i] != nums[x]:
                        nums[i], nums[x] = nums[x], nums[i]
                        break
                else:
                    return i
            else:
                i += 1

        return i