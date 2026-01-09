import subprocess
import platform
import time
import os

def cek_OS():
    try:
        # Kita kembalikan string sederhana agar mudah dicek di fungsi lain
        return platform.system()
    except Exception as e:
        return f"Gagal: {e}"

def loop_ip(interval_detik=60):
    os_name = cek_OS()
    
    # Cek apakah OS adalah Linux
    if os_name == "Linux":
        # Cek apakah user adalah root (wajib untuk anonsurf)
        if os.geteuid() != 0:
            print("Error: Jalankan skrip ini dengan sudo!")
            return

        print(f"Sistem terdeteksi: {os_name}. Memulai loop ganti IP...")
        
        try:
            while True:
                print("\n--- Mengganti Identitas (Anonsurf) ---")
                
                # Menjalankan anonsurf myip untuk melihat IP saat ini
                subprocess.run(["anonsurf", "myip"], check=False)
                
                # Menjalankan perintah ganti identitas (change identity)
                # anonsurf change sering digunakan untuk mendapatkan exit node baru
                subprocess.run(["anonsurf", "change"], check=True)
                
                print(f"Selesai. Menunggu {interval_detik} detik untuk pergantian berikutnya...")
                time.sleep(interval_detik)
                
        except KeyboardInterrupt:
            print("\nLoop dihentikan oleh pengguna.")
        except subprocess.CalledProcessError as e:
            print(f"Gagal menjalankan Anonsurf: {e}")
        except Exception as e:
            print(f"Terjadi kesalahan: {e}")
    else:
        print(f"Maaf, Anonsurf tidak tersedia untuk OS: {os_name}")

# Memanggil fungsi
loop_ip(30) # Ganti IP setiap 30 detik