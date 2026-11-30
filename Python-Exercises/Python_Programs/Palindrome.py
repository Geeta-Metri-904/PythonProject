class Solution:
    def isPalindrome(self, x: int) -> bool:
        original_number = str(x)
        reverse_number = original_number[::-1]
        if original_number == reverse_number:
            return True
        else:
            return False

palindrome = Solution().isPalindrome(10)
print(palindrome)
