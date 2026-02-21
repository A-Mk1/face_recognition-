import tkinter as tk
from tkinter import filedialog, messagebox
import os
import shutil
import threading

from train_faces import train
from recognize_faces import baise

DATASET_DIR = "E:/mokadetection/.vscode/dataset"


root = tk.Tk()
root.title("Face Recognition System")
root.geometry("450x350")


tk.Label(root, text="نظام التعرف على الوجوه", font=("Arial", 16, "bold")).pack(pady=10)



tk.Label(root, text="اسم الشخص").pack()
name_entry = tk.Entry(root, width=30)
name_entry.pack(pady=5)


def add_images():
    name = name_entry.get().strip()
    if not name:
        messagebox.showerror("خطأ", "يرجى إدخال الاسم")
        return

    files = filedialog.askopenfilenames(
        title="اختر صور الوجه",
        filetypes=[("Images", "*.jpg *.png *.jpeg")]
    )

    if not files:
        return

    person_dir = os.path.join(DATASET_DIR, name)
    os.makedirs(person_dir, exist_ok=True)

    for file in files:
        shutil.copy(file, person_dir)

    messagebox.showinfo("تم", f"تمت إضافة {len(files)} صور")



def train_faces():
    def task():
        count = train()
        messagebox.showinfo("نجاح", f"تم استخراج {count} بصمة وجه")

    threading.Thread(target=train).start()



def run_camera():
    threading.Thread(target=baise).start()


tk.Button(root, text="➕ إضافة صور", width=25, command=add_images).pack(pady=8)
tk.Button(root, text="🧠 بدء التدريب", width=25, command=train_faces).pack(pady=8)
tk.Button(root, text="🎥 تشغيل الكاميرا", width=25, command=run_camera).pack(pady=8)

root.mainloop()
