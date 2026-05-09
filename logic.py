import tkinter as tk
from tkinter import filedialog
from pathlib import Path
from send2trash import send2trash
import shutil


image_paths = [
    ".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".tif",
    ".webp", ".svg", ".ico", ".heic", ".heif", ".raw", ".cr2",
    ".nef", ".orf", ".sr2", ".psd", ".ai", ".eps"
]

document_paths = [
    ".txt", ".md", ".pdf", ".doc", ".docx", ".odt", ".rtf",
    ".tex", ".wpd", ".pages",
    ".xls", ".xlsx", ".ods", ".csv",
    ".ppt", ".pptx", ".odp",
    ".epub", ".mobi", ".azw", ".azw3",
    ".log", ".json", ".xml", ".yaml", ".yml",
    ".ini", ".cfg"
]

exe_paths = [
    ".exe", ".msi", ".bat", ".cmd", ".sh", ".bin", ".run",
    ".app", ".apk", ".jar", ".com", ".gadget", ".wsf"
]

video_paths = [
    ".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm",
    ".mpeg", ".mpg", ".m4v", ".3gp", ".3g2", ".ts", ".vob",
    ".ogv", ".rm", ".rmvb", ".asf", ".divx", ".f4v"
]

audio_paths = [
    ".mp3", ".wav", ".flac", ".aac", ".ogg", ".wma",
    ".m4a", ".aiff", ".alac", ".opus", ".amr",
    ".mid", ".midi", ".caf"
]

archive_paths = [
    ".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz",
    ".tgz", ".tbz2", ".lz", ".lzma", ".z", ".cab",
    ".iso", ".dmg", ".jar"
]

other_paths = [
    ".py", ".js", ".ts", ".java", ".c", ".cpp", ".cs",
    ".html", ".css", ".php", ".rb", ".go", ".rs", ".swift",
    ".kt", ".sh", ".ps1",
    ".ttf", ".otf", ".woff", ".woff2", ".fon",
    ".dll", ".sys", ".dat", ".db", ".sqlite", ".bak",
    ".tmp", ".cache", ".lock",
    ".torrent", ".ics", ".vcf"
]

class UI:
    pass

ui = UI()

class Logic:
    def __init__(self, ui):
        self.ui = ui
        self.files_found = []
        self.filepath_to_clean = None
        self.filepath_to_new_folder = None
        self.file_sizes = 0
        self.progress = 0
        self.mapping = {
            "Documents": (document_paths, "Document"),
            "Images": (image_paths, "Image"),
            "Videos": (video_paths, "Video"),
            "Music": (audio_paths, "Audio"),
            "Archives": (archive_paths, "Archive"),
            "Executables": (exe_paths, "Executable"),
            "Others": (other_paths, "Other"),
        }

    def browse(self):
        self.filepath_to_clean = filedialog.askdirectory()
        if not self.filepath_to_clean:
            return
        self.ui.select_folder_ent.delete("0", tk.END)
        self.ui.select_folder_ent.insert("0", str(self.filepath_to_clean))

    def _scan_files(self):
        self.files_found = []
        self.file_sizes = 0
        self.ui.progress["value"] = 0
        self.ui.progress_lbl.config(text="Progress:")

        if self.ui.select_folder_ent.get() == "":
            self.ui.scan_text.config(state="normal")
            self.ui.scan_text.delete("1.0", tk.END)
            self.ui.scan_text.insert("1.0", " Please select a folder first")
            self.ui.scan_text.config(state=tk.DISABLED)
            return
        self.ui.scan_text.config(state="normal")
        self.ui.scan_text.delete("1.0", tk.END)

        for var, option in zip(self.ui.chk_vars, self.ui.options):
            if var.get():
                paths, file_type = self.mapping[option]
                self.scan_files(paths=paths, file_type=file_type)

        self.ui.scan_text.config(state=tk.DISABLED)

    def scan_files(self, paths, file_type):
        count = 0
        if self.ui.select_folder_ent.get() == "":
            self.ui.scan_text.config(state="normal")
            self.ui.scan_text.delete("1.0", tk.END)
            self.ui.scan_text.insert(tk.END, " Please select a folder first")
            self.ui.scan_text.config(state=tk.DISABLED)
            return
        path = Path(self.ui.select_folder_ent.get())
        files = path.glob("*")
        for file in files:
            if file.suffix in paths:
                count += 1
                self.files_found.append(file)
                self.file_sizes += file.stat().st_size
        if count != 0:
            self.ui.scan_text.config(state="normal")
            self.ui.scan_text.insert(tk.END, f"{count} {file_type} files found\n")
        self.ui.scan_text.config(state=tk.DISABLED)

    def start_clean(self):
        choice = self.ui.selected_option.get()
        if not choice:
            return

        self.i = 0
        self.done_size = 0

        def step():
            if self.i >= len(self.files_found):
                self.ui.progress["value"] = 100
                self.ui.progress_lbl.config(text=f"{len(self.files_found)}/{len(self.files_found)} Cleaned")
                self.ui.scan_text.config(state="normal")
                self.ui.scan_text.delete("1.0", tk.END)
                self.ui.scan_text.insert(tk.END, " Cleaning Finished!")
                self.ui.scan_text.config(state=tk.DISABLED)
                return

            file = self.files_found[self.i]

            try:
                size = file.stat().st_size
                self.done_size += size

                if self.file_sizes == 0:
                    progress = 100
                else:
                    progress = (self.done_size / self.file_sizes) * 100
                    self.ui.progress["value"] = progress

                self.ui.progress_lbl.config(
                    text=f"{self.i + 1}/{len(self.files_found)} Cleaned"
                )
                path = Path(file)
                if choice == "Delete Files":
                    path.unlink()
                elif choice == "Move to Trash":
                    send2trash(str(file))
                elif choice == "Move to Folder":
                    for key, value in self.mapping.items():
                        if file.suffix in value[0]:
                            directory_path = Path(fr"{self.filepath_to_new_folder}/{key}")
                            directory_path.mkdir(exist_ok=True)

                            target_file = directory_path / file.name
                            counter = 1
                            while target_file.exists():
                                target_file = directory_path / f"{file.stem} ({counter}){file.suffix}"
                                counter += 1
                            shutil.move(str(file), str(target_file))
                            break
            except FileNotFoundError:
                self.ui.scan_text.config(state="normal")
                self.ui.scan_text.delete("1.0", tk.END)
                self.ui.scan_text.insert(tk.END, " Error couldn't find file")
                self.ui.scan_text.config(state=tk.DISABLED)
            self.i += 1
            self.ui.window.after(10, step)

        step()


    def select_folder(self):
        self.filepath_to_new_folder = filedialog.askdirectory()
        if not self.filepath_to_new_folder:
            return
