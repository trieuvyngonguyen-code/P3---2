names = ["Danh", "Vy", "Ngoc", "Minh"]
# scores = [5, 6, 7, 8]
# # print(scores[3])
# # print(names[1])
# # print(names[-1]) # -1 là phần tử cuối cùng
# print(names[0:4])
# print(names[:3])

# names.append("Bao") # thêm vào cuối ds
# print(names)

# names.insert(1, "Kiet") # thêm vào vị trí mình muốn
# print(names)

# print(len(names)) # đếm số pt trong ds

# del names[1] # xóa thứ tự vị trí của pt
# print(names)

# number = [5,10,15,20,25]
# print(number[0])
# print(number[4])
# print(number[0:3])

# a = []
# a.append("5")
# a.append("10")
# a.append("15")
# a.append("20")
# a.append("25")
# print(a)
# del a[3]
# print(a)

# numbers = []

# numbers += [1,2,3,4,5]
# print(numbers)
# numbers.pop(2)

# print(numbers)

# for i in names:
#     print(i)

# for i in range(len(names)):
#     print(i)

# b = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# for i in b:
#     if i % 2 == 0:
#         print(i)

# numbers = []
# for i in range(5):
#     num = int(input("Nhập số: "))
#     numbers.append(num)
# max_num = max(numbers)
# print(max_num)

numbers = []
for i in range(5):
    num = int(input("Nhập số: "))
    numbers.append(num)
max_num = max(numbers)
numbers.remove(max_num)
second_max = max(numbers)
print(second_max)