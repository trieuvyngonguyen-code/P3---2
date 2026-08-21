# -----------BÀI 1-----------
fruits = ["Apple", "Banana"]

numbers = [1, 2, 3, 4, 5, 6, 7]

mixed = [1, "ABC", True]
# index dương bắt đầu ở vị trí số 0
print(mixed[0])

print(fruits[1])
# index âm
# -1 là vị trí cuối cùng của ds
print("Index âm: ", numbers[-1])
print("Slice number", numbers[1:5]) # số cuối sẽ -1

# thêm vào danh sách
# append
print("Trước khi append", fruits)
fruits.append("Lime")
print("Sau khi append", fruits)
# insert (chèn vào vị trí bất kì)
print("Trước khi insert", mixed)
mixed.insert(1, "Hello")
print("Sau khi insert", mixed)

# đếm số phần tử
# len (length)
print("Độ dài của mảng mixed là: ", len(mixed))

# xóa phần tử
# del (delete)
del mixed[1]
print("Mixed sau khi xóa: ",mixed)

mon_hoc = ["Toán", "Văn", "Anh", "Lý", "Hóa"]
print("Môn đầu tiên:", mon_hoc[0])
print("Môn cuối cùng:", mon_hoc[-1])
mon_hoc.append(4)
print("List sau khi append số 4: ", mon_hoc)
mon_hoc.insert(0, 10)
print("List sau khi insert số 10: ", mon_hoc)

# -----------BÀI 2-----------
# tuple (giống list, không thể thay đổi dữ liệu)
color = ("Red", "Green", "Blue")
print(color[0])
print(color[-1])
print(color[1:3])

# dictionary (cú pháp key:value)
student = {
    "name": "Vy",
    "age": 16,
    "subject": "Django"
}
print(student["subject"]) # in
student["school"] = "Teky" # thêm
print("Dictionary sau khi thêm: ", student)
student["age"] = 10 # sửa
print("Dictionary sau khi sửa: ", student)
del student["school"] # xóa
print("Dictionary sau khi xóa: ", student)
# lặp qua dictionary (for)
# lấy key
for a in student.keys():
    print(a)
# lấy value
for b in student.values():
    print(b)
# lấy cả hai (key trước, value sau)
for key, value in student.items():
    print(key, ":", value)