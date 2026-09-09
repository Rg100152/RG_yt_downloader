# 📥 RG YT Downloader

**RG YT Downloader** is a clean, modern, and user-friendly desktop application built using **Python (Tkinter)** and powered by **yt-dlp**. It provides an intuitive graphical user interface (GUI) to download videos from YouTube and various other video platforms without needing to use complex command-line prompts.

This project's elegant layout and multi-threaded processing architecture were co-created using AI assistance.

---

## ✨ Features

*   **Multi-Tab Interface:** Features an organized 4-tab system for seamless workflow navigation:
    *   📥 **Download:** Paste video URLs and download them instantly.
    *   🔄 **Convert:** Convert downloaded videos to multiple formats (Upcoming).
    *   📊 **Activity:** Monitor active downloads and history.
    *   ▶️ **Play:** Playback downloaded media within the app.
*   **Aesthetic UI Design:** Designed with a sleek, sky-blue (`#5BA3E0`) theme, flat modern buttons, and a customized YouTube-style vector logo.
*   **Multi-Threaded Architecture:** Utilizes background `Threading` to execute downloads, preventing the GUI from freezing or becoming unresponsive.
*   **Easy Path Customization:** Automatically routes and saves your downloaded videos securely inside your system's `Documents` folder by default.

---

## 🛠️ Prerequisites

To run this desktop client, you need **Python 3.x** installed on your system along with the following package:

```bash
pip install yt-dlp
```
*(Note: Core modules like `tkinter`, `os`, `threading`, and `pathlib` are standard libraries bundled directly with Python, so no extra installations are required for them.)*

---

## 🚀 Getting Started

Follow these steps to run the application locally on your machine:

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   ```
2. **Navigate into the project directory:**
   ```bash
   cd RG_yt_downloader
   ```
3. **Execute the Python script:**
   ```bash
   python rg_yt.py
   ```

---

## 🎨 UI Layout & Components

*   **Top Header:** Houses a red-and-white canvas logo with large "RG YT" branding. Includes utility layout buttons like *Upgrade Now!*, *Help dropdown*, and *Facebook Share*.
*   **Main Notebook:** A crisp white workspace block dividing core application actions into native operational tabs.
*   **Footer Status Bar:** Displays essential corporate project tags alongside official credits for the development squad.

---

## 👥 Meet the Team

This desktop client was developed and engineered by the following team members:
*   **Raj Gautam**
*   **Pankaj Yadav**
*   **Vivek Pal**
*   **Rishab Pandey**
*   **Rishab Kannaujiya**

---

## 📄 License

This utility application is open-source and free to modify or distribute.
