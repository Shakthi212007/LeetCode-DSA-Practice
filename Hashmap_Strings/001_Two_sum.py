class Solution:
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
    
        seen={}

        for index,number in enumerate(nums):
            required=target-number

            if required in seen:
                return [seen[required],index]
            
            seen[number]=index
                
