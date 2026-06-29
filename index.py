# usaid = 22
# zain = 21

# if usaid > zain :
#     print("zain gandu hy")
# num=int(input("Enter the number"))
# for z in range(num):
#  print(z)

# num=input("Enter the number")
# for z in range(int(num)):
#  print(z)

# mylist = ["apple", "banana", "cherry"]
# print(mylist," is a fruit")
# for fruit in mylist:
#     print(fruit ," is a fruit")

# s = input()
# k = int(input())

# for i in range(0, len(s), k):
#     part = s[i:i+k]
#     result = ""

#     for ch in part:
#         if ch not in result:
#             result += ch

#     print(result)





# x = input()
# y = int(input())

# for i in range(0,len(x),y):
#     part = x[i:i+y]
#     result = ""
#     for ch in part :
#         if ch not in result:
#             result += ch

#     print (result)        


n = int(input())

words = []
count = []

for i in range(n):
    word = input()

    if word in words:
        index = words.index(word)
        count[index] += 1
    else:
        words.append(word)
        count.append(1)

print(len(words))
print(*count)



















