import tkinter as tk
from speech import listen
from brain import process
import threading

app = tk.Tk()
app.title("Shashank AI 🤖")
app.geometry("400x400")
app.configure(bg="#0f172a")

label = tk.Label(app, text="Press mic & speak", font=("Arial", 14), fg="white", bg="#0f172a")
label.pack(pady=40)


def start():
    threading.Thread(target=run_assistant, daemon=True).start()


def run_assistant():
    command = listen()
    app.after(0, update_label, command)


def update_label(command):
    label.config(text=command if command else "Kuch sunai nahi diya 😅")
    threading.Thread(target=process, args=(command,), daemon=True).start()


btn = tk.Button(app, text="🎤 Speak", command=start, font=("Arial", 16))
btn.pack(pady=20)

app.mainloop()