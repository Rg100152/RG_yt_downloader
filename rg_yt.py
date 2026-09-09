import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import yt_dlp
import os
import threading
from pathlib import Path

class RGVideoDownloader:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("RG YT Downloader")
        self.root.geometry("720x480")
        self.root.resizable(False, False)
        self.root.configure(bg="#5BA3E0")

        self.save_path = str(Path.home() / "Documents")
        self.setup_ui()

    def setup_ui(self):
        top_frame = tk.Frame(self.root, bg="#5BA3E0", height=70)
        top_frame.pack(fill="x")
        top_frame.pack_propagate(False)

        logo_frame = tk.Frame(top_frame, bg="#5BA3E0")
        logo_frame.pack(side="left", padx=15, pady=8)

        canvas = tk.Canvas(logo_frame, width=55, height=55, bg="#5BA3E0", highlightthickness=0)
        canvas.pack(side="left")
        canvas.create_oval(2, 2, 53, 53, fill="#E53935", outline="#B71C1C", width=2)
        canvas.create_polygon(18, 15, 18, 40, 42, 27.5, fill="white")

        title_lbl = tk.Label(logo_frame, text="RG", font=("Arial", 28, "bold"), fg="#1A237E", bg="#5BA3E0")
        title_lbl.pack(side="left", padx=(5, 0))
        sub_lbl = tk.Label(logo_frame, text="YT", font=("Arial", 18, "bold"), fg="#0D47A1", bg="#5BA3E0")
        sub_lbl.pack(side="left", pady=(12, 0))

        btn_frame = tk.Frame(top_frame, bg="#5BA3E0")
        btn_frame.pack(side="right", padx=10, pady=12)

        upgrade_btn = tk.Button(btn_frame, text="Upgrade Now!", bg="#E53935", fg="white",
                                font=("Arial", 10, "bold"), relief="flat", padx=12, pady=4,
                                command=lambda: messagebox.showinfo("Upgrade", "PRO features coming soon"))
        upgrade_btn.pack(side="left", padx=5)

        help_btn = tk.Button(btn_frame, text="Help ▾", bg="#E3F2FD", fg="#1565C0",
                             font=("Arial", 9), relief="flat", padx=8, pady=3)
        help_btn.pack(side="left", padx=3)

        share_btn = tk.Button(btn_frame, text="f Share", bg="#1877F2", fg="white",
                              font=("Arial", 9, "bold"), relief="flat", padx=8, pady=3)
        share_btn.pack(side="left", padx=3)

        notebook = ttk.Notebook(self.root)
        notebook.pack(fill="both", expand=True, padx=12, pady=(0, 5))

        style = ttk.Style()
        style.configure("TNotebook", background="#5BA3E0")
        style.configure("TNotebook.Tab", padding=[12, 4], font=("Arial", 10))
        style.map("TNotebook.Tab", background=[("selected", "white")])

        self.download_tab = tk.Frame(notebook, bg="white")
        notebook.add(self.download_tab, text="Download")

        convert_tab = tk.Frame(notebook, bg="white")
        notebook.add(convert_tab, text="Convert")
        activity_tab = tk.Frame(notebook, bg="white")
        notebook.add(activity_tab, text="Activity")
        play_tab = tk.Frame(notebook, bg="white")
        notebook.add(play_tab, text="Play")

        self.build_download_tab()

        footer = tk.Frame(self.root, bg="#5BA3E0", height=30)
        footer.pack(fill="x", side="bottom")
        footer.pack_propagate(False)

        footer_text = "About RG | Video Sites | FAQ | Contact Us   |   Team: Raj Gautam, Pankaj Yadav, Vivek Pal, Rishab Pandey, Rishab Kannaujiya"
        tk.Label(footer, text=footer_text, bg="#5BA3E0", fg="white", font=("Arial", 8)).pack(pady=6)

    def build_download_tab(self):
        main = tk.Frame(self.download_tab, bg="white", padx=20, pady=15)
        main.pack(fill="both", expand=True)

        tk.Label(main, text="Enter the URL of the video you want to download (e.g. http://www.facebook.com/...)",
                 bg="white", fg="#333", font=("Arial", 9)).pack(anchor="w", pady=(0, 6))

        url_frame = tk.Frame(main, bg="white")
        url_frame.pack(fill="x", pady=(0, 12))

        self.url_entry = tk.Entry(url_frame, font=("Arial", 10), relief="solid", bd=1)
        self.url_entry.pack(side="left", fill="x", expand=
