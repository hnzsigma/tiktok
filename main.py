import os
import sys
import subprocess
import datetime

def install_and_import(package):
    try:
        __import__(package)
    except ImportError:
        print(f"Modul '{package}' tidak ditemukan. Menginstal secara otomatis...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])

install_and_import("yt_dlp")

import yt_dlp

DOWNLOAD_PATH = "/storage/emulated/0/Download"

def get_timestamp_filename():
    now = datetime.datetime.now()
    return now.strftime("TikTok_%Y%m%d%H%M%S")

def download_tiktok(is_audio_only):
    link = input("\n[?] Link TikTok : ").strip()
    if not link:
        return

    filename = get_timestamp_filename()
    ext = "mp3" if is_audio_only else "mp4"
    
    os.makedirs(DOWNLOAD_PATH, exist_ok=True)
    
    output_template = os.path.join(DOWNLOAD_PATH, f"{filename}.%(ext)s")
    final_path = os.path.join(DOWNLOAD_PATH, f"{filename}.{ext}")

    print("\nMendownload dari TikTok...")
    print(f"Simpan sebagai : {filename}.{ext}")

    ydl_opts = {
        'outtmpl': output_template,
        'noplaylist': True,
    }

    if is_audio_only:
        ydl_opts.update({
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        })

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([link])
        print(f"\033[92mTersimpan: {final_path}\033[0m")
    except Exception as e:
        print(f"\033[91mError: {e}\033[0m")

def menu():
    print("\n")
    print("\033[97m[\033[92m01\033[97m] Download Video TikTok")
    print("\033[97m[\033[92m02\033[97m] Download Audio TikTok")
    print("\033[97m[\033[92m00\033[97m] Exit")
    print("\n")

def run():
    while True:
        menu()
        pick = input("\033[97m[#] Pilih : \033[0m").strip()

        if pick in ['0', '00']:
            break
        elif pick in ['1', '01']:
            download_tiktok(is_audio_only=False)
        elif pick in ['2', '02']:
            download_tiktok(is_audio_only=True)
        else:
            print("\033[91mPilihan tidak valid.\033[0m")

if __name__ == "__main__":
    run()