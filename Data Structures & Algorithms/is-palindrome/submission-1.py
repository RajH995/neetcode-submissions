import re 

class Solution:
    def isPalindrome(self, s: str) -> bool:

        my_s = re.sub(r'[^a-zA-Z0-9]', '', s)
        left = 0 
        right = len(my_s) - 1
        while left < right:
            if my_s[left].lower() == my_s[right].lower():
                left += 1
                right -= 1
            else:
                return False
        
        return True

            