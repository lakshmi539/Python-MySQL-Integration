class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.lower()
        new=" "
        for i in s:
            if i.isalnum():
                new+=i
        print(new)
sl=Solution()
string="A man, a plan, a canal: Panama"

sl.isPalindrome(string)