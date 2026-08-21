# import ttkbootstrap as ttk
# import tkinter as tk

# window = ttk.Window(themename = "superhero")

# window.title("Danh sách môn học")
# window.geometry("400x300")

# listbox = tk.Listbox(window)
# listbox.pack()
# listbox.insert(tk.END, "Python")
# listbox.insert(tk.END, "Java")
# listbox.insert(tk.END, "C#")
# listbox.insert(tk.END, "C++")

# def chon_mon():
#     chon = listbox.get(listbox.curselection())
#     print("Bạn đã chọn môn: ", chon)

# button = ttk.Button(window, text = "Chọn môn", bootstyle = "sucess", command = chon_mon)
# button.pack()

# label = ttk.Label(window,text="Vui long chon mon")
# label.pack()

# window.mainloop()

#1 index duơng
# index âm -1
# pokemon = ["Pikachu","Charmander","Bulbasaur"]
# print(pokemon[-1])
# pokemon.append()
# pokemon.insert(1,"Mew Two")
# print(len(pokemon))
# del pokemon[0]


# #tuple
# pokemon = ("Pikachu","Charmander","Bulbasaur")


# key:value
# pokemon = {
#     "name": "Pikachu",
#     "type": "Electric",
# }

# print(pokemon["type"])

# pokemon["level"] = 10
# del pokemon["level"]

# for key in pokemon.keys():
#     print(key)

# for value in pokemon.values():
#     print(value)

# for key, value in pokemon.items():
#     print(key,":",value)

# types = ("Electric", "Fire", "Water", "Grass")

# pikachu = {
#     "name": "Pikachu",
#     "type": types[0]
# }
# charmander = {
#     "name": "Charmander",
#     "type": types[1]
# }
# squirtle = {
#     "name": "Squirtle",
#     "type": types[2]
# }

# pokemon_list = []
# pokemon_list.append(pikachu)
# pokemon_list.append(charmander)
# pokemon_list.append(squirtle)

from tkinter import *
from tkinter.ttk import Combobox

window = Tk()

listbox = Listbox(window)

listbox.pack()
listbox.insert(END, "Pikachu")
selected = listbox.get(listbox.curselection())

combo = Combobox(window)
combo["value"] = (
    "Fire",
    "Water",
    "Electric"
)
combo.pack()

window.mainloop()