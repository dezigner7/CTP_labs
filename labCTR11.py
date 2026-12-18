import tkinter as tk
from tkinter import messagebox
import urllib.request
import json

def get_github_info():
    repo_owner = entry_name.get().strip()
    if not repo_owner:
        messagebox.showwarning("Внимание", "Введите имя репозитория/владельца!")
        return
    if "/" in repo_owner:
        repo_owner = repo_owner.split("/")[0]
        
    url = "https://api.github.com/users/" + repo_owner
    
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Python-App"})
        with urllib.request.urlopen(req) as response:
            raw_data = response.read().decode("utf-8")
            data = json.loads(raw_data)
        result_data = {
            "company": data.get("company"),
            "created_at": data.get("created_at"),
            "email": data.get("email"),
            "id": data.get("id"),
            "name": data.get("name"),
            "url": data.get("url")
        }
        
        filename = repo_owner + "_info.json"
        with open(filename, "w", encoding="utf-8") as out_file:
            json.dump(result_data, out_file, indent=4, ensure_ascii=False)
            
        messagebox.showinfo("Успех", "Данные успешно сохранены в файл:\n" + filename)
        
    except Exception as e:
        messagebox.showerror("Ошибка", "Не удалось получить данные:\n" + str(e))


root = tk.Tk()
root.title("GitHub API Parser (Вариант 5)")
root.geometry("400x180")

label_prompt = tk.Label(root, text="Введите имя репозитория (для варианта 5 — rust-lang):")
label_prompt.pack(pady=15)

entry_name = tk.Entry(root, width=30)
entry_name.insert(0, "rust-lang") 
entry_name.pack(pady=5)

btn_fetch = tk.Button(root, text="Получить и сохранить JSON", command=get_github_info)
btn_fetch.pack(pady=15)

root.mainloop()
