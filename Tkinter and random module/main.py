import tkinter as tk
import random


window = tk.Tk()
window.title("Random project")
window.geometry("1500x1280")
window.resizable(False, False)
window.config(background="black", padx=26, pady=26)


label = tk.Label(window, text="Текст",
                font=("Monaco", 26, "bold"),
                background="black",
                foreground="white")
label.pack(expand=True)


def press():
    label.config(text="Кнопка нажата!")
    print("Кнопка нажата!")


def reset():
    label.config(text="Текст", background="black", foreground="white")
    window.config(background="black")
    print("Сброс")


def rnd():
    number = random.randint(1, 200)
    colors = {"чёрный": "black", "белый": "white", "синий": "blue",
            "красный": "red", "розовый": "pink", "зелёный": "green",
            "фиолетовый": "purple"}
    color_name = random.choice(list(colors))
    window.config(background=colors[color_name])
    label.config(background=colors[color_name])
    if color_name in ("белый", "розовый"):
        label.config(foreground="black")
    else:
        label.config(foreground="white")
    label.config(text=f"Случайное число: {number}")
    print(f"Число: {number}, цвет: {color_name}")


button = tk.Button(window, text="Нажать",
                font=("Monaco", 26, "italic"),
                command=press)
button.pack(pady=5)


button1 = tk.Button(window, text="Сброс",
                    font=("Courier New", 18, "overstrike"),
                    command=reset)
button1.pack(pady=5)


button2 = tk.Button(window, text="Рандом",
                    font=("Times New Roman", 17, "italic"),
                    command=rnd)
button2.pack(pady=5)
window.mainloop()