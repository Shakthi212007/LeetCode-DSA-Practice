class Solution(object):
    def moveZeroes(self, numbers):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """

        position=0
        for current in range(len(numbers)):
            if numbers[current]!=0:
                numbers[current],numbers[position]=numbers[position],numbers[current]
                position+=1
            
        return numbers
