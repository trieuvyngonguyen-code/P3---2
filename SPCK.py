# import ttkbootstrap as ttk

# window = ttk.Window(themename = "cyborg")
# window.title("Quản lí học sinh")
# window.geometry("600x600")

# label_title = ttk.Label(
#     window,
#     text = "Quản lí học sinh",
#     font = ("Arial", 22, "bold"),
#     bootstyle = "info"
# )
# label_title.pack(pady = 10)

# frame_input = ttk.Frame(window)
# frame_input.pack(pady = 10)

# label_name = ttk.Label(
#     frame_input,
#     text = "Tên học sinh",
#     font = ("Arial", 22)
# )
# label_name.grid(row = 0, column = 0)

# entry_name = ttk.Entry(
#     frame_input,
#     width = 35,
#     bootstyle = "success"
# )
# entry_name.grid(row = 0, column = 1)

# window.mainloop()



# listbox (tkinter)
# import tkinter as tk

# window = tk.Tk()
# window.title("Quan ly bo suu tap")

# bo_suu_tap = []

# # viet def 
# def update_listbox():
#     listbox.delete(0,"end")
#     for item in bo_suu_tap:
#         listbox.insert("end",item["ten"])

# def insert():
#     ten = entry_ten.get()
#     bo_suu_tap.append({
#         'ten' : ten
#     })
#     update_listbox()

# 0. cho
# 1. meo
# 2. gian
# list = ["cho","meo","gian"]
# del list[<int>] 

# abc = listbox.curselection() lấy vị trí đang chọn 
# abc = [1]
# abc[0] = 1
# del list[abc[0]]# abc = [2]
# abc[0] = 2

# def delete():
#     abc = listbox.curselection() # không trả về kiểu int mà trả kiểu list abc = []
#     if abc:
#         del bo_suu_tap[abc[0]]
#         update_listbox()
# label = tk.Label(window,text="Ten vat pham")
# label.pack()


# entry_ten = tk.Entry(window)
# entry_ten.pack()

# insert_button = tk.Button(window,text="Insert",command=insert)
# insert_button.pack()
# delete_button = tk.Button(window,text="Delete",command=delete)
# delete_button.pack()

# listbox = tk.Listbox(window)
# listbox.pack()

# window.mainloop()



import ttkbootstrap as ttk
import tkinter as tk
from tkinter import *
from tkinter import messagebox

window = ttk.Window(themename="superhero")
window.title("Quản lí học sinh")
window.geometry("650x500")
for i in range(4):
    window.columnconfigure(i, weight=1)

label_title = ttk.Label(
    window,
    text="QUẢN LÍ HỌC SINH",
    font=("Arial",20,"bold"),
    bootstyle="info"
)
label_title.grid(
    row = 0,
    column = 1, 
    columnspan = 4, 
    pady = 20,
    sticky = "ew"
)

label_name = ttk.Label(
    window,
    text = "Tên học sinh"
)
label_name.grid(
    row=1,                       
    column=0,                           
    padx=(20,10),                          
    pady=10,
    sticky="e"                            
)

entry1 = ttk.Entry(
    window,
    width=30                  
)
entry1.grid(
    row=1,                          
    column=1,
    padx=(0,20),                          
    pady=10,
    sticky="w"                      
)

label_class = ttk.Label(
    window,
    text = "Lớp"
)
label_class.grid(
    row=2,                       
    column=0,                           
    padx=(20,10),                          
    pady=10,
    sticky="e"                            
)

entry2 = ttk.Entry(
    window,
    width=30                  
)
entry2.grid(
    row=2,                          
    column=1,
    padx=(0,20),                          
    pady=10,
    sticky="w"                      
)

ds_hs = [
     {'ten':'An', 'lop': '10'},
     {'ten':'Dũng', 'lop': '7'}
]

label_ds = ttk.Label(
    window,
    text="Danh sách học sinh",
    bootstyle="info"
)
label_ds.grid(
    row=3,
    column=1,
    columnspan=2,
    pady=(10,5)
)

listbox = tk.Listbox(
    window,
    width=30,
    height=10
)
listbox.grid(
    row=4,
    column=1,
    columnspan=2,
    pady=10
)

frame_detail = ttk.LabelFrame(
    window, 
    text = "Chi tiết"
)
frame_detail.grid(
    row=3,
    column=3,
    rowspan=2,
    padx=15,
    pady=10,
    sticky="n"
)

for item in ds_hs:
        listbox.insert("end",item["ten"])

# Hàm cập nhạt listbox 
def update_listbox():
    listbox.delete(0,"end")
    for item in ds_hs:
        listbox.insert("end",item["ten"])

# Hàm thêm
def insert():
    ten = entry1.get().strip().title()
    lop = entry2.get().strip()
    if not ten:
        messagebox.showwarning(
             "Thông báo",
             "Vui lòng nhập tên học sinh"
        ) 
        return
    if not lop:
        messagebox.showwarning(
             "Thông báo",
             "Vui lòng nhập lớp"
        ) 
        return
    ds_hs.append({
        'ten' : ten,       
        'lop' : lop
    })
    update_listbox()

# Hàm xóa
def delete():
    abc = listbox.curselection()
    if abc:
        del ds_hs[abc[0]]
        update_listbox()
    if not abc:
        messagebox.showwarning(
             "Thông báo",
             "Vui lòng chọn học sinh cần xóa"
        )
        return

# Hàm làm mới
def refresh():
    entry1.delete(0, END)
    entry2.delete(0, END)

# Hàm chỉnh sửa
def edit():
    abc = listbox.curselection()
    ten = entry1.get().strip().title()
    lop = entry2.get().strip()
    if not abc:
        messagebox.showwarning(
            "Thông báo",
            "Vui lòng chọn học sinh cần sửa"
        )
        return
    ds_hs[abc[0]] = {
        'ten' : ten,
        'lop' : lop
    }
    update_listbox()

# Hàm chi tiết
def show_detail(event):
    abc = listbox.curselection()
    if abc:
        item = ds_hs[abc[0]] 
        label_ten.config(
            text = f"Tên: {item['ten']}"
        )
        label_lop.config(
            text = f"Lớp: {item['lop']}"
        )
# event
listbox.bind(
    "<<ListboxSelect>>",
    show_detail
)

# 0. Minecraft
# 1. Roblox
# abc = [2]
# abc[0] = 1
# ds_hs[abc]
# ds_hs[[2]]

# .strip() xóa khoảng trắng đầu và cuối
# "     Gundam     " -> "Gundam"
# .title() viết hóa chữ cái đầu tiên mỗi từ
# "gundam bandai" -> "Gundam Bandai"
# .capitalize() Viết hoa chữ cái đầu tiên
# "gundam bandai" -> "Gundam bandai"

# Nút
insert_button = ttk.Button(window, text="Insert", width=10, command = insert, bootstyle="success")
insert_button.grid(
    row=5, column=0, pady=10
)
delete_button = ttk.Button(window, text="Delete", width=10, command = delete, bootstyle="success")
delete_button.grid(
    row=5, column=1, pady=10
)
refresh_button = ttk.Button(window, text="Refresh", width=10, command = refresh, bootstyle="success")
refresh_button.grid(
    row=5, column=2, pady=10
)
edit_button = ttk.Button(window, text="Edit", width=10, command = edit, bootstyle="success")
edit_button.grid(
    row=5, column=3, pady=10
)

label_ten = ttk.Label(
    frame_detail,
    text="Tên: ")
label_ten.grid(
    row=0,
    column=0,
    padx=10,
    pady=5,
    sticky="w"
)

label_lop = ttk.Label(
    frame_detail,
    text="Lớp: "
)
label_lop.grid(
    row=1,
    column=0,
    padx=10,
    pady=5,
    sticky="w"
)

window.mainloop() 