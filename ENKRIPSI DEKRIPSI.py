# ============================================================
# Program Kriptografi - Vigenere Cipher + XOR File Encryption
# Enkripsi dan Dekripsi teks menggunakan algoritma Vigenere
# Enkripsi dan Dekripsi file (video, gambar, dll) menggunakan XOR
#
# Fitur Tambahan:
# - SHA-256 Hash File
# - Pengukuran Waktu Proses
# - Informasi Ukuran File
# - Mode CLI (Terminal) dan Mode GUI (Tkinter)
# ============================================================

import hashlib
import time
import os
import sys
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext


# ============================================================
# BAGIAN 1 - VIGENERE CIPHER (untuk teks)
# ============================================================

def vigenere_encrypt(plaintext, key):
    """Mengenkripsi plaintext menggunakan kunci Vigenere."""
    plaintext = plaintext.upper()
    key = key.upper()
    ciphertext = []
    key_index = 0

    for char in plaintext:
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - ord('A')
            encrypted_char = chr(
                (ord(char) - ord('A') + shift) % 26 + ord('A')
            )
            ciphertext.append(encrypted_char)
            key_index += 1
        else:
            ciphertext.append(char)

    return ''.join(ciphertext)


def vigenere_decrypt(ciphertext, key):
    """Mendekripsi ciphertext menggunakan kunci Vigenere."""
    ciphertext = ciphertext.upper()
    key = key.upper()
    plaintext = []
    key_index = 0

    for char in ciphertext:
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - ord('A')
            decrypted_char = chr(
                (ord(char) - ord('A') - shift + 26) % 26 + ord('A')
            )
            plaintext.append(decrypted_char)
            key_index += 1
        else:
            plaintext.append(char)

    return ''.join(plaintext)


# ============================================================
# BAGIAN 2 - XOR CIPHER (untuk file)
# ============================================================

def xor_file(input_path, output_path, key):
    """
    Mengenkripsi atau mendekripsi file menggunakan XOR.
    XOR bersifat simetris.
    """

    key_bytes = key.encode('utf-8')
    key_length = len(key_bytes)

    try:
        with open(input_path, 'rb') as f_in:
            data = f_in.read()

        result = bytearray()

        for i, byte in enumerate(data):
            xor_byte = byte ^ key_bytes[i % key_length]
            result.append(xor_byte)

        with open(output_path, 'wb') as f_out:
            f_out.write(result)

        return True

    except FileNotFoundError:
        print(f"Error: File '{input_path}' tidak ditemukan!")
        return False

    except Exception as e:
        print(f"Error: {e}")
        return False


# ============================================================
# BAGIAN 3 - SHA-256 HASH FILE
# ============================================================

def sha256_file(path):
    """
    Menghasilkan hash SHA-256 dari file.
    Digunakan untuk verifikasi integritas data.
    """

    sha = hashlib.sha256()

    with open(path, "rb") as f:
        while True:
            data = f.read(4096)

            if not data:
                break

            sha.update(data)

    return sha.hexdigest()


# ============================================================
# BAGIAN 4 - INFORMASI FILE
# ============================================================

def info_file_dict(path):
    """
    Mengembalikan info file (ukuran & hash) sebagai dict.
    Digunakan baik oleh CLI maupun GUI.
    """
    ukuran = os.path.getsize(path)
    hash_sha = sha256_file(path)
    return {"ukuran": ukuran, "hash": hash_sha}


def tampilkan_info_file(path):
    """
    Menampilkan ukuran file dan hash SHA-256 (versi CLI/print).
    """
    info = info_file_dict(path)

    print("\n===== INFORMASI FILE =====")
    print(f"Ukuran File : {info['ukuran']:,} byte")
    print(f"SHA-256     : {info['hash']}")


# ============================================================
# BAGIAN 5 - VERIFIKASI FILE
# ============================================================

def verifikasi_file_dict(file_asli, file_dekripsi):
    """
    Membandingkan file asli dengan file hasil dekripsi
    menggunakan SHA-256 dan ukuran file. Mengembalikan dict hasil.
    """
    hash_asli = sha256_file(file_asli)
    hash_dekripsi = sha256_file(file_dekripsi)

    ukuran_asli = os.path.getsize(file_asli)
    ukuran_dekripsi = os.path.getsize(file_dekripsi)

    return {
        "hash_asli": hash_asli,
        "hash_dekripsi": hash_dekripsi,
        "ukuran_asli": ukuran_asli,
        "ukuran_dekripsi": ukuran_dekripsi,
        "identik": hash_asli == hash_dekripsi,
    }


def verifikasi_file(file_asli, file_dekripsi):
    """
    Membandingkan file asli dengan file hasil dekripsi
    menggunakan SHA-256 dan ukuran file (versi CLI/print).
    """

    try:
        hasil = verifikasi_file_dict(file_asli, file_dekripsi)

        print("\n===== HASIL PENGUJIAN =====")
        print(f"SHA-256 File Asli     : {hasil['hash_asli']}")
        print(f"SHA-256 File Dekripsi : {hasil['hash_dekripsi']}")

        print(f"\nUkuran File Asli      : {hasil['ukuran_asli']:,} byte")
        print(f"Ukuran File Dekripsi  : {hasil['ukuran_dekripsi']:,} byte")

        if hasil["identik"]:
            print("\nSTATUS : BERHASIL")
            print("File hasil dekripsi IDENTIK dengan file asli")
        else:
            print("\nSTATUS : GAGAL")
            print("File hasil dekripsi BERBEDA dengan file asli")

    except Exception as e:
        print(f"\nError verifikasi: {e}")


# ============================================================
# BAGIAN 6 - MENU VIGENERE (CLI)
# ============================================================

def menu_vigenere():
    """Menu untuk enkripsi/dekripsi teks dengan Vigenere."""

    print("\n--- VIGENERE CIPHER (Teks) ---")
    print("1. Enkripsi teks")
    print("2. Dekripsi teks")

    sub = input("Pilih (1/2): ")

    teks = input("Masukkan teks  : ")
    kunci = input("Masukkan kunci : ")

    if not kunci.isalpha():
        print("Error: Kunci hanya boleh berisi huruf!")
        return

    if sub == "1":
        hasil = vigenere_encrypt(teks, kunci)
        print(f"\nCiphertext : {hasil}")

    elif sub == "2":
        hasil = vigenere_decrypt(teks, kunci)
        print(f"\nPlaintext  : {hasil}")

    else:
        print("Pilihan tidak valid!")


# ============================================================
# BAGIAN 7 - MENU XOR (CLI)
# ============================================================

def menu_xor():
    """Menu untuk enkripsi/dekripsi file dengan XOR."""

    print("\n--- XOR CIPHER (File: Video, Gambar, PDF, dll) ---")
    print("1. Enkripsi file")
    print("2. Dekripsi file")

    sub = input("Pilih (1/2): ")

    if sub == "1":

        input_path = input("Masukkan path file asli            : ")
        output_path = input("Masukkan path file hasil enkripsi  : ")
        kunci = input("Masukkan kunci                     : ")

        print("\nSedang mengenkripsi file...")

        start = time.time()

        sukses = xor_file(input_path, output_path, kunci)

        end = time.time()

        if sukses:
            print("\n=== HASIL ENKRIPSI ===")
            print("Enkripsi berhasil!")
            print(f"File terenkripsi disimpan di: {output_path}")
            print(f"Waktu proses: {end - start:.4f} detik")

            tampilkan_info_file(output_path)

    elif sub == "2":

        file_asli = input("Masukkan path file asli            : ")
        input_path = input("Masukkan path file terenkripsi     : ")
        output_path = input("Masukkan path file hasil dekripsi  : ")
        kunci = input("Masukkan kunci                     : ")

        print("\nSedang mendekripsi file...")

        start = time.time()

        sukses = xor_file(input_path, output_path, kunci)

        end = time.time()

        if sukses:
            print("\n=== HASIL DEKRIPSI ===")
            print("Dekripsi berhasil!")
            print(f"File asli dipulihkan di: {output_path}")
            print(f"Waktu proses: {end - start:.4f} detik")

            tampilkan_info_file(output_path)

            # Verifikasi integritas
            verifikasi_file(file_asli, output_path)

    else:
        print("Pilihan tidak valid!")


# ============================================================
# BAGIAN 8 - MENU UTAMA (CLI)
# ============================================================

def main_cli():

    print("=" * 55)
    print("             PROGRAM KRIPTOGRAFI")
    print("      Vigenere Cipher + XOR File Encryption")
    print("=" * 55)

    print("1. Enkripsi/Dekripsi TEKS (Vigenere Cipher)")
    print("2. Enkripsi/Dekripsi FILE (XOR Cipher)")
    print("0. Keluar")

    pilihan = input("\nPilih menu (0/1/2): ")

    if pilihan == "1":
        menu_vigenere()

    elif pilihan == "2":
        menu_xor()

    elif pilihan == "0":
        print("Program selesai. Terima kasih!")

    else:
        print("Pilihan tidak valid!")


# ============================================================
# BAGIAN 9 - GUI (TKINTER)
# ============================================================

class KriptografiGUI:
    """
    Antarmuka grafis (GUI) untuk Program Kriptografi.
    Terdiri dari 2 tab: Vigenere Cipher (teks) dan XOR Cipher (file).
    """

    def __init__(self, root):
        self.root = root
        self.root.title("Program Kriptografi - Vigenere & XOR")
        self.root.geometry("640x560")
        self.root.resizable(False, False)

        # Notebook (tab) utama
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)

        self.tab_vigenere = ttk.Frame(notebook)
        self.tab_xor = ttk.Frame(notebook)

        notebook.add(self.tab_vigenere, text="Vigenere Cipher (Teks)")
        notebook.add(self.tab_xor, text="XOR Cipher (File)")

        self._build_tab_vigenere()
        self._build_tab_xor()

    # --------------------------------------------------------
    # TAB 1 - VIGENERE CIPHER
    # --------------------------------------------------------
    def _build_tab_vigenere(self):
        frame = self.tab_vigenere

        ttk.Label(
            frame, text="VIGENERE CIPHER", font=("Segoe UI", 14, "bold")
        ).pack(pady=(15, 5))

        # Input teks
        ttk.Label(frame, text="Teks (plaintext / ciphertext):").pack(
            anchor="w", padx=20, pady=(10, 0)
        )
        self.txt_input = scrolledtext.ScrolledText(frame, height=6, width=70)
        self.txt_input.pack(padx=20, pady=5)

        # Kunci
        key_frame = ttk.Frame(frame)
        key_frame.pack(padx=20, pady=5, fill="x")
        ttk.Label(key_frame, text="Kunci (huruf saja):").pack(side="left")
        self.entry_key_vigenere = ttk.Entry(key_frame, width=30)
        self.entry_key_vigenere.pack(side="left", padx=10)

        # Tombol aksi
        btn_frame = ttk.Frame(frame)
        btn_frame.pack(pady=15)
        ttk.Button(
            btn_frame, text="Enkripsi", command=self._aksi_vigenere_enkripsi
        ).pack(side="left", padx=5)
        ttk.Button(
            btn_frame, text="Dekripsi", command=self._aksi_vigenere_dekripsi
        ).pack(side="left", padx=5)
        ttk.Button(
            btn_frame, text="Bersihkan", command=self._aksi_vigenere_bersihkan
        ).pack(side="left", padx=5)

        # Output
        ttk.Label(frame, text="Hasil:").pack(anchor="w", padx=20, pady=(10, 0))
        self.txt_output_vigenere = scrolledtext.ScrolledText(
            frame, height=8, width=70, state="disabled"
        )
        self.txt_output_vigenere.pack(padx=20, pady=5)

    def _aksi_vigenere_enkripsi(self):
        self._proses_vigenere(mode="enkripsi")

    def _aksi_vigenere_dekripsi(self):
        self._proses_vigenere(mode="dekripsi")

    def _proses_vigenere(self, mode):
        teks = self.txt_input.get("1.0", "end").strip()
        kunci = self.entry_key_vigenere.get().strip()

        if not teks:
            messagebox.showwarning("Peringatan", "Teks tidak boleh kosong!")
            return

        if not kunci or not kunci.isalpha():
            messagebox.showerror("Error", "Kunci hanya boleh berisi huruf, dan tidak boleh kosong!")
            return

        if mode == "enkripsi":
            hasil = vigenere_encrypt(teks, kunci)
            label = "Ciphertext"
        else:
            hasil = vigenere_decrypt(teks, kunci)
            label = "Plaintext"

        self.txt_output_vigenere.config(state="normal")
        self.txt_output_vigenere.delete("1.0", "end")
        self.txt_output_vigenere.insert("end", f"{label}:\n{hasil}")
        self.txt_output_vigenere.config(state="disabled")

    def _aksi_vigenere_bersihkan(self):
        self.txt_input.delete("1.0", "end")
        self.entry_key_vigenere.delete(0, "end")
        self.txt_output_vigenere.config(state="normal")
        self.txt_output_vigenere.delete("1.0", "end")
        self.txt_output_vigenere.config(state="disabled")

    # --------------------------------------------------------
    # TAB 2 - XOR CIPHER (FILE)
    # --------------------------------------------------------
    def _build_tab_xor(self):
        frame = self.tab_xor

        ttk.Label(
            frame, text="XOR CIPHER (FILE)", font=("Segoe UI", 14, "bold")
        ).pack(pady=(15, 5))

        # File asli / input
        self.path_input = self._buat_baris_file(
            frame, "File Input (asli / terenkripsi):"
        )

        # File output
        self.path_output = self._buat_baris_file(
            frame, "File Output (hasil proses):", is_save=True
        )

        # File asli pembanding (khusus dekripsi, opsional)
        self.path_pembanding = self._buat_baris_file(
            frame, "File Asli untuk Verifikasi (opsional, saat dekripsi):"
        )

        # Kunci
        key_frame = ttk.Frame(frame)
        key_frame.pack(padx=20, pady=10, fill="x")
        ttk.Label(key_frame, text="Kunci:").pack(side="left")
        self.entry_key_xor = ttk.Entry(key_frame, width=30)
        self.entry_key_xor.pack(side="left", padx=10)

        # Tombol aksi
        btn_frame = ttk.Frame(frame)
        btn_frame.pack(pady=10)
        ttk.Button(
            btn_frame, text="Enkripsi File", command=self._aksi_xor_enkripsi
        ).pack(side="left", padx=5)
        ttk.Button(
            btn_frame, text="Dekripsi File", command=self._aksi_xor_dekripsi
        ).pack(side="left", padx=5)

        # Output log
        ttk.Label(frame, text="Log Proses:").pack(anchor="w", padx=20, pady=(10, 0))
        self.txt_log_xor = scrolledtext.ScrolledText(
            frame, height=10, width=70, state="disabled"
        )
        self.txt_log_xor.pack(padx=20, pady=5)

    def _buat_baris_file(self, parent, label_text, is_save=False):
        """Membuat satu baris: label + entry path + tombol Browse."""
        row = ttk.Frame(parent)
        row.pack(padx=20, pady=4, fill="x")

        ttk.Label(row, text=label_text).pack(anchor="w")

        sub_row = ttk.Frame(row)
        sub_row.pack(fill="x", pady=2)

        entry = ttk.Entry(sub_row, width=55)
        entry.pack(side="left", padx=(0, 5))

        def browse():
            if is_save:
                path = filedialog.asksaveasfilename(title=label_text)
            else:
                path = filedialog.askopenfilename(title=label_text)
            if path:
                entry.delete(0, "end")
                entry.insert(0, path)

        ttk.Button(sub_row, text="Browse...", command=browse).pack(side="left")

        return entry

    def _log_xor(self, teks):
        self.txt_log_xor.config(state="normal")
        self.txt_log_xor.insert("end", teks + "\n")
        self.txt_log_xor.see("end")
        self.txt_log_xor.config(state="disabled")

    def _bersihkan_log_xor(self):
        self.txt_log_xor.config(state="normal")
        self.txt_log_xor.delete("1.0", "end")
        self.txt_log_xor.config(state="disabled")

    def _aksi_xor_enkripsi(self):
        self._proses_xor(mode="enkripsi")

    def _aksi_xor_dekripsi(self):
        self._proses_xor(mode="dekripsi")

    def _proses_xor(self, mode):
        input_path = self.path_input.get().strip()
        output_path = self.path_output.get().strip()
        file_pembanding = self.path_pembanding.get().strip()
        kunci = self.entry_key_xor.get().strip()

        if not input_path or not output_path or not kunci:
            messagebox.showwarning(
                "Peringatan",
                "File input, file output, dan kunci wajib diisi!"
            )
            return

        self._bersihkan_log_xor()
        self._log_xor(f"Sedang melakukan {mode}...")

        start = time.time()
        sukses = xor_file(input_path, output_path, kunci)
        end = time.time()

        if not sukses:
            self._log_xor("GAGAL: periksa kembali path file Anda.")
            messagebox.showerror("Error", "Proses gagal. Periksa path file.")
            return

        self._log_xor(f"{mode.capitalize()} berhasil!")
        self._log_xor(f"Waktu proses : {end - start:.4f} detik")

        try:
            info = info_file_dict(output_path)
            self._log_xor(f"Ukuran File  : {info['ukuran']:,} byte")
            self._log_xor(f"SHA-256      : {info['hash']}")
        except Exception as e:
            self._log_xor(f"Gagal membaca info file: {e}")

        # Verifikasi otomatis jika user mengisi file pembanding (umumnya saat dekripsi)
        if mode == "dekripsi" and file_pembanding:
            try:
                hasil = verifikasi_file_dict(file_pembanding, output_path)
                self._log_xor("\n--- HASIL VERIFIKASI ---")
                self._log_xor(f"SHA-256 Asli     : {hasil['hash_asli']}")
                self._log_xor(f"SHA-256 Dekripsi : {hasil['hash_dekripsi']}")
                if hasil["identik"]:
                    self._log_xor("STATUS: BERHASIL (file identik)")
                else:
                    self._log_xor("STATUS: GAGAL (file berbeda)")
            except Exception as e:
                self._log_xor(f"Gagal verifikasi: {e}")

        messagebox.showinfo("Selesai", f"Proses {mode} selesai!\nLihat log untuk detail.")


def main_gui():
    root = tk.Tk()
    app = KriptografiGUI(root)
    root.mainloop()


# ============================================================
# BAGIAN 10 - PEMILIHAN MODE (CLI atau GUI)
# ============================================================

def main():
    """
    Menentukan mode jalan program:
    - Jika dijalankan dengan argumen "cli"  -> mode terminal
    - Jika dijalankan dengan argumen "gui"  -> mode GUI langsung
    - Jika tanpa argumen -> tanya user mau pilih mode apa
    """

    if len(sys.argv) > 1:
        mode = sys.argv[1].lower()
        if mode == "cli":
            main_cli()
            return
        elif mode == "gui":
            main_gui()
            return

    print("=" * 55)
    print("             PROGRAM KRIPTOGRAFI")
    print("      Vigenere Cipher + XOR File Encryption")
    print("=" * 55)
    print("Pilih mode tampilan:")
    print("1. Mode Terminal (CLI)")
    print("2. Mode Jendela/Grafis (GUI)")

    pilihan_mode = input("\nPilih (1/2): ").strip()

    if pilihan_mode == "2":
        main_gui()
    else:
        main_cli()


if __name__ == "__main__":
    main()