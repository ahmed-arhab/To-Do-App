import tkinter as tk 
from tkinter import messagebox
import json
import os

#opening variable for file name
file_name = "GUI.json"

def load():
    if os.path.exists(file_name):
        with open (file_name, "r") as file:
            return json.load(file)
    
    return[]

def save():
    #Getting from the list
    task = tasks_list.get(0, tk.END)
    with open(file_name, "w") as files:
        json.dump(list(task), files)


def add_task():
    task_1 = task_entry.get()
    if task_1 != "":
        tasks_list.insert(tk.END, task_1)
        task_entry.delete(0, tk.END)
        save()

    else:
        messagebox.showwarning("Warning", "You Must Enter a Task!!!")

def delete_task():
    try:
        select = tasks_list.curselection()[0]
        tasks_list.delete(select)
        save()  #auto saving

    except IndexError:
        messagebox.showwarning("Warning", "Please select a task to delete!!!!")


#window initiating 
window = tk.Tk()
window.title("To-Do list")
window.geometry("400x420")
window.configure(bg="#94e3ee")

#User Interface Elements
tk.Label(window, text = "Task Manager" , font = ("Calbri", 16 , "bold"), bg='#94e3ee').pack(pady=10)

task_entry = tk.Entry (window, font= ("Arial", 12), width=30)
task_entry.pack(pady=5)

tk.Button(window, text="Add task", command=add_task, bg="#28ee22", fg='white').pack(pady=5)

tasks_list = tk.Listbox(window, font=("Arial", 12), width=40, height=12)
tasks_list.pack(pady=10, padx=10)

tk.Button(window, text="Delete Task", command=delete_task, bg="#f01f1f", fg="white").pack(pady=5)

#Load existing tasks into the List box on startup

initial_tasks = load()
for item in initial_tasks :
    tasks_list.insert(tk.END, item)

window.mainloop()

#FINISHED