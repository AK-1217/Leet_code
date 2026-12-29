class Solution:

  def threeSumClosest(self, nums: list[int], target: int) -> int:
    nums.sort()
    n = len(nums)
    closest = nums[0] + nums[1] + nums[2]

    for i in range(n - 2):
      left, right = i + 1, n - 1
      while left < right:
        current = nums[i] + nums[left] + nums[right]

        if current == target:
          return current

        if abs(current - target) < abs(closest - target):
          closest = current

        if current < target:
          left += 1
        else:
          right -= 1

    return closest