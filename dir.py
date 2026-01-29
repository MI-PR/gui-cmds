import tkinter as tk #python gui
from tkinter import filedialog #select from files
import subprocess #run cmd

#window
root=tk.Tk()
root.title("DIR GUI")
root.geometry("700x500")
root.configure(bg="#1e1e1e")

#label
path_label=tk.Label(root,text="Enter the path: ",
                    bg="#1e1e1e",
                    fg="white")
path_label.pack()

#textbox
path_entry=tk.Entry(root,width=60,
                    bg="#2b2b2b",
                    fg="white",
                    insertbackground="white")
path_entry.pack(pady=5)
path_entry.insert(0,"C:\\")

#browse button
def browse_folder():
    folder_selected=filedialog.askdirectory()
    
    if folder_selected:
        path_entry.delete(0,tk.END)
        path_entry.insert(0,folder_selected)

browse_button=tk.Button(root,text="Browse",command=browse_folder,
                        bg="#333333",
                        fg="white",
                        activebackground="#444444",
    activeforeground="white")
browse_button.pack(pady=5)

#display box
output_box=tk.Text(root,height=20,width=85,
                   bg="#2b2b2b",
                   fg="white",
                   insertbackground="white")
output_box.pack(pady=10)

#run command
def run_dir():
    path=path_entry.get()
    command=f'dir "{path}"'
    result=subprocess.run(command,capture_output=True,text=True,shell=True)
    
    output_box.delete(1.0,tk.END)
    
    if result.returncode==0:
        output_box.insert(tk.END,result.stdout)
    else:
        output_box.insert(tk.END,"Error:\n"+result.stderr)

run_button=tk.Button(root,text="List Files",command=run_dir,
                     bg="#333333",
                     fg="white",
                     activebackground="#444444",
                     activeforeground="white")
run_button.pack(pady=5)

root.mainloop()