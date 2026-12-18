import tkinter as tk
from tkinter import ttk, messagebox, filedialog


root = tk.Tk()
root.title("Загоруйко Дмитрий Александрович")  
root.geometry("450x300")


def open_file():
    filepath = filedialog.askopenfilename(
        title="Выберите текстовый файл",
        filetypes=(("Текстовые файлы", "*.txt"), ("Все файлы", "*.*"))
    )
    if filepath:
        with open(filepath, "r", encoding="utf-8") as file:
            content = file.read()
            text_area.delete("1.0", tk.END)
            text_area.insert(tk.END, content)
        notebook.select(tab3)


main_menu = tk.Menu(root)
file_menu = tk.Menu(main_menu, tearoff=0)
file_menu.add_command(label="Загрузить текст из файла", command=open_file)
main_menu.add_cascade(label="Файл", menu=file_menu)
root.config(menu=main_menu)

style = ttk.Style()
style.theme_use("default")
style.configure("TNotebook.Tab", padding=[25, 8])

notebook = ttk.Notebook(root)
notebook.pack(expand=True, fill="both", padx=10, pady=10)

#1 ВКЛАДКА: КАЛЬКУЛЯТОР
tab1 = ttk.Frame(notebook)
notebook.add(tab1, text="Калькулятор")

calc_frame = tk.Frame(tab1)
calc_frame.pack(pady=40)

entry_num1 = tk.Entry(calc_frame, width=10)
entry_num1.grid(row=0, column=0, padx=5)

combo_op = ttk.Combobox(calc_frame, values=["+", "-", "*", "/"], width=4, state="readonly")
combo_op.current(0)
combo_op.grid(row=0, column=1, padx=5)

entry_num2 = tk.Entry(calc_frame, width=10)
entry_num2.grid(row=0, column=2, padx=5)

def calculate():
    try:
        a = float(entry_num1.get())
        b = float(entry_num2.get())
        op = combo_op.get()
        
        if op == "+":
            res = a + b
        elif op == "-":
            res = a - b
        elif op == "*":
            res = a * b
        elif op == "/":
            if b == 0:
                messagebox.showerror("Ошибка", "На ноль делить нельзя!")
                return
            res = a / b
            
        label_result.config(text="Результат: " + str(res))
    except ValueError:
        messagebox.showerror("Ошибка", "Введите корректные числа!")

btn_calc = tk.Button(calc_frame, text="=", width=4, command=calculate)
btn_calc.grid(row=0, column=3, padx=5)

label_result = tk.Label(tab1, text="Результат: ", font=("Arial", 11))
label_result.pack(pady=10)

#2 ВКЛАДКА: ЧЕКБОКСЫ
tab2 = ttk.Frame(notebook)
notebook.add(tab2, text="Выбор варианта")

var1 = tk.BooleanVar()
var2 = tk.BooleanVar()
var3 = tk.BooleanVar()

chk_frame = tk.Frame(tab2)
chk_frame.pack(pady=25)

tk.Checkbutton(chk_frame, text="Первый", variable=var1).pack(anchor="w", pady=2)
tk.Checkbutton(chk_frame, text="Второй", variable=var2).pack(anchor="w", pady=2)
tk.Checkbutton(chk_frame, text="Третий", variable=var3).pack(anchor="w", pady=2)

def show_choice():
    selected = []
    if var1.get():
        selected.append("первый вариант")
    if var2.get():
        selected.append("второй вариант")
    if var3.get():
        selected.append("третий вариант")
        
    if selected:
        messagebox.showinfo("Ваш выбор", "Вы выбрали: " + ", ".join(selected))
    else:
        messagebox.showinfo("Ваш выбор", "Вы ничего не выбрали")

btn_show = tk.Button(tab2, text="Показать выбор", command=show_choice)
btn_show.pack(pady=10)

#3 ВКЛАДКА: РАБОТА С ТЕКСТОМ
tab3 = ttk.Frame(notebook)
notebook.add(tab3, text="Работа с текстом")

text_area = tk.Text(tab3, wrap="word")
text_area.pack(expand=True, fill="both", padx=10, pady=10)


root.mainloop()
