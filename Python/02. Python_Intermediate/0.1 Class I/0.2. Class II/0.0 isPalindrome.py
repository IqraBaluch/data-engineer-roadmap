
# class Solution:
#     def isPalindrome(a):
#         data = []
#         for i in a:
#             if i.isalnum():
#                 data.append(i)

#         data = "".join(data)
#         palindrom = data[::-1]

#         if data == palindrom:
#             return True

#         else:
#             return False

a = "('!#$level!!!')"

class Solution:
    def isPalindrome(self,a):
        data = []
        for i in a:
            if i.isalnum():
                data.append(i)

        data = "".join(data).lower()
        palindrom = data[::-1]

        if data == palindrom:
            return True

        else:
            return False

print(Solution().isPalindrome(a))

assert Solution().isPalindrome(a) == True

b = 'abcd!!!'

assert Solution().isPalindrome(b) == False

c = "Aba"

assert Solution().isPalindrome(c) == True