class Solution(object):
    def sortedSquares(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        left=0
        right=len(nums)-1
        position=len(nums)-1
        squared=[0]*len(nums)
        while left<=right:
            if nums[left]**2>nums[right]**2:
                squared[position]=nums[left]**2
                left+=1
            else:
                squared[position]=nums[right]**2
                right-=1
            position-=1
        return squared


        
