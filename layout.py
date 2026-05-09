import tkinter as tk
from tkinter import ttk
import ctypes
from logic import Logic
from logic import UI
import sys
import os


def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)


ui = UI()
logic = Logic(ui)
window = tk.Tk()
window.title("File Cleaning Utility")
window.resizable(False, False)
ctypes.windll.shcore.SetProcessDpiAwareness(1)
icon_path = resource_path("static/file_cleaner_icon.png")

try:
    icon = tk.PhotoImage(file=icon_path)
    window.iconphoto(True, icon)
except Exception as e:
    print("Icon error:", e)


main_frm = tk.Frame(master=window, width=1000, height=125)
main_frm.grid(row=0, column=0, pady=15)


created_frames = {}

frames = {
    "sel_folder_frm": dict(width=1020, height=75),
    "file_type_frm": dict(width=1020, height=180),
    "clean_up_frm": dict(width=1020, height=180),
    "buttons_frm": dict(width=1020, height=120),
    "scan_results_frm": dict(width=1020, height=330),
    "progress_frm": dict(width=1020, height=130)
}

for frm, dim in frames.items():
    if frm == "buttons_frm":
        created_frames[frm] = tk.Frame(
            main_frm,
            **dim,
        )
    else:
        created_frames[frm] = tk.Frame(
            main_frm,
            **dim,
            borderwidth=2,
            highlightthickness=2,
            highlightbackground="#D3D3D3",
        )

    created_frames[frm].grid_propagate(False)
for row, frame in enumerate(created_frames.values()):
    frame.grid(row=row, column=0, sticky="ew", padx=15, pady=15)


sel_folder_frm = created_frames["sel_folder_frm"]

select_folder_lbl = tk.Label(
    master=sel_folder_frm,
    text="Select Folder:",
    font=("Arial", 25, "bold")
)
select_folder_lbl.grid(column=0, row=0, sticky="w", padx=15)

select_folder_ent = tk.Entry(
    master=sel_folder_frm,
    width=50,
    font=("Arial", 15)
)
select_folder_ent.grid(column=1, row=0, padx=15, pady=15, ipady=5)

browse_btn = tk.Button(
    master=sel_folder_frm,
    text="Browse",
    width=10,
    font=("Arial", 17),
    relief=tk.GROOVE,
    highlightbackground="#D3D3D3",
    highlightthickness=2,
    command=logic.browse
)
browse_btn.grid(column=2, row=0, sticky="", padx=15)


# File type filters
file_type_frm = created_frames["file_type_frm"]

file_type_lbl = tk.Label(
    master=main_frm,
    text="File Type Filters:",
    font=("Arial", 20)
)
file_type_lbl.grid(row=1, column=0, columnspan=4, sticky="nw", padx=35, pady=(5, 10))

empty = tk.Label(master=file_type_frm, text="", height=2)
empty.grid(column=0, row=0)

empty = tk.Label(master=file_type_frm, text="", height=1, width=10)
empty.grid(column=0, row=2, rowspan=2)

style = ttk.Style()
style.configure("Big.TCheckbutton", font=("Arial", 20))

options = [
    "Documents", "Images", "Videos", "Music",
    "Archives", "Executables", "Others"
]

chk_vars = []

max_cols = 5
row = 1
col = 0

for option in options:
    var = tk.BooleanVar()
    chk_vars.append(var)

    chk = ttk.Checkbutton(
        master=file_type_frm,
        text=option,
        style="Big.TCheckbutton",
        variable=var
    )
    chk.grid(row=row, column=col, padx=20, pady=10, sticky="w")

    col += 1
    if col >= max_cols:
        col = 0
        row += 1


# Clean Up Options
clean_up_frm = created_frames["clean_up_frm"]

clean_up_lbl = tk.Label(
    master=main_frm,
    text="Clean Up Options:",
    font=("Arial", 20)
)
clean_up_lbl.grid(row=2, column=0, columnspan=4, sticky="nw", padx=35, pady=(5, 10))

empty = tk.Label(master=clean_up_frm, text="", height=2)
empty.grid(column=0, row=0)

empty = tk.Label(master=clean_up_frm, text="", height=1, width=10)
empty.grid(column=0, row=2, rowspan=2)

options_move = [
    "Move to Trash", "Move to Folder", "Delete Files"
]

max_cols = 2
row = 1
col = 0

style = ttk.Style()
style.configure("Big.TRadiobutton", font=("Arial", 20))

selected_option = tk.StringVar()


def update_cleanup_button(*args):
    choice = selected_option.get()

    if choice == "Move to Folder":
        clean_up_btn.config(
            text="Select...",
            command=logic.select_folder,
            state="normal"
        )
    else:
        clean_up_btn.config(state=tk.DISABLED)


selected_option.trace_add("write", update_cleanup_button)

for option in options_move:
    rad_btn = ttk.Radiobutton(
        master=clean_up_frm,
        text=option,
        value=option,
        style="Big.TRadiobutton",
        variable=selected_option
    )
    rad_btn.grid(row=row, column=col, padx=25, pady=10, sticky="w")

    col += 1
    if col >= max_cols:
        col = 0
        row += 1

clean_up_btn = tk.Button(
    master=clean_up_frm,
    text="Select...",
    relief=tk.GROOVE,
    font=("Arial", 20),
    state=tk.DISABLED
)
clean_up_btn.grid(row=1, column=3, padx=25, pady=10, sticky="w", ipadx=15)


# Scan and clean buttons
buttons_frm = created_frames["buttons_frm"]

buttons_frm.columnconfigure(0, weight=1)
buttons_frm.columnconfigure(1, weight=1)
buttons_frm.rowconfigure(0, weight=1)

border_scan = tk.Frame(master=buttons_frm, bg="#658CBB")
border_scan.grid(row=0, column=0, sticky="w", padx=40)

scan_files_btn = tk.Button(
    master=border_scan,
    relief=tk.GROOVE,
    text="Scan Files",
    font=("Arial", 30),
    command=logic._scan_files
)
scan_files_btn.grid(row=0, column=0, padx=5, pady=5, ipadx=50)


border_start = tk.Frame(master=buttons_frm, bg="#658CBB")
border_start.grid(row=0, column=1, sticky="e", padx=40)

start_clean_btn = tk.Button(
    master=border_start,
    relief=tk.GROOVE,
    text="Start Cleaning",
    font=("Arial", 30),
    command=logic.start_clean
)
start_clean_btn.grid(row=0, column=0, padx=5, pady=5, ipadx=50)


# Scan Results
scan_results_frm = created_frames["scan_results_frm"]

scan_res_lbl = tk.Label(
    master=main_frm,
    text="Scan Results:",
    font=("Arial", 20)
)
scan_res_lbl.grid(row=4, column=0, columnspan=4, sticky="nw", padx=35, pady=(5, 10))

scan_text = tk.Text(
    master=main_frm,
    height=4.5,
    width=42,
    font=("Arial", 30),
    highlightbackground="#D3D3D3"
)
scan_text.insert("1.0", " Scan results will show here...")
scan_text.config(state=tk.DISABLED)
scan_text.grid(row=4, column=0)


# Progress
progress_frm = created_frames["progress_frm"]

progress_lbl = tk.Label(
    master=main_frm,
    text="Progress:",
    font=("Arial", 20)
)
progress_lbl.grid(row=5, column=0, columnspan=4, sticky="nw", padx=35, pady=(5, 10))

progress = ttk.Progressbar(
    master=main_frm,
    orient=tk.HORIZONTAL,
    length=950,
    mode="determinate"
)
progress.grid(row=5, column=0, columnspan=3, padx=45, pady=15, ipady=15)

ui.window = window
ui.progress = progress
ui.progress_lbl = progress_lbl
ui.select_folder_ent = select_folder_ent
ui.scan_text = scan_text
ui.chk_vars = chk_vars
ui.options = options
ui.selected_option = selected_option

window.mainloop()