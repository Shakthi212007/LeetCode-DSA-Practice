class Solution(object):
    def reverseVowels(self, string):
        """
        :type s: str
        :rtype: str
        """
        left=0
        right=len(string)-1
        character=list(string)
        vowels=set("aeiouAEIOU")
        while(left<right):
            if character[left] not in vowels:
                left+=1
            elif character[right] not in vowels:
                right-=1
            else:
                character[left],character[right]=character[right],character[left]
                left+=1
                right-=1
        return "".join(character)
     
