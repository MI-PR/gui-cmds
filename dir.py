import tkinter as tk #python gui
from tkinter import filedialog #select from files
import subprocess #run cmd

#window
root=tk.Tk()
root.title("DIR GUI")
root.geometry("700x550")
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

#flags
show_subfolders=tk.BooleanVar()
simple_list=tk.BooleanVar()
only_folders=tk.BooleanVar()
sort_option=tk.StringVar(value="N (name)")

#grid positioning
flags_frame=tk.Frame(root,
                     bg="#1e1e1e")
flags_frame.pack(pady=10)

tk.Checkbutton(flags_frame, text="Include Subfolders (/S)", variable=show_subfolders,
               bg="#1e1e1e",
               fg="white",
               selectcolor="#2b2b2b",
               activebackground="#444444").grid(row=0, column=0, sticky="w", padx=10, pady=5)

tk.Checkbutton(flags_frame, text="Simple List (Bare Format) (/B)", variable=simple_list,
               bg="#1e1e1e",
               fg="white",
               selectcolor="#2b2b2b").grid(row=0, column=1, sticky="w", padx=10, pady=5)

tk.Checkbutton(flags_frame, text="Only Folders (/A:D)", variable=only_folders,
               bg="#1e1e1e",
               fg="white",
               selectcolor="#2b2b2b").grid(row=1, column=0, sticky="w", padx=10, pady=5)


tk.Label(flags_frame,text="Sort By : ",
         bg="#1e1e1e",
         fg="white").grid(row=1, column=1, sticky="w")

sort_menu=tk.OptionMenu(flags_frame,sort_option,
                        "N (name)",
                        "S (size)",
                        "D (date)")
sort_menu.config(bg="#333333",
                 fg="white")
sort_menu.grid(row=1, column=1, padx=5)

sort_map={
    "N (name)":"N",
    "S (size)":"S",
    "D (date)":"D"
}

#display box
output_box=tk.Text(root,height=20,width=85,
                   bg="#2b2b2b",
                   fg="white",
                   insertbackground="white")
output_box.pack(pady=10)

#run command
def run_dir():
    path=path_entry.get()
    
    flags=""
    
    if show_subfolders.get():
        flags+=" /S"
    if simple_list.get():
        flags+=" /B"
    if only_folders.get():
        flags+=" /A:D"
    
    flags+=f" /O:{sort_map[sort_option.get()]}"
    
    command=f'dir "{path}"{flags}'
    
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