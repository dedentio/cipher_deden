import tkinter as tk
from tkinter import ttk, filedialog, messagebox

def caesar_cipher(text, shift, mode):
    result = ""
    for char in text:
        if char.isalpha():
            base = 'A' if char.isupper() else 'a'
            if mode == "encrypt":
                result += chr((ord(char) - ord(base) + shift) % 26 + ord(base))
            else:
                result += chr((ord(char) - ord(base) - shift) % 26 + ord(base))
        else:
            result += char
    return result

def vigenere_cipher(text, key, mode):
    result = ""
    key = key.upper()
    key_index = 0
    for char in text:
        if char.isalpha():
            base = 'A' if char.isupper() else 'a'
            k = ord(key[key_index % len(key)]) - ord('A')
            if mode == "encrypt":
                result += chr((ord(char.upper()) - ord('A') + k) % 26 + ord('A'))
            else:
                result += chr((ord(char.upper()) - ord('A') - k) % 26 + ord('A'))
            key_index += 1
        else:
            result += char
    return result

def browse_input_file():
    filename = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")])
    if filename:
        input_file_var.set(filename)

def browse_output_file():
    filename = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text Files", "*.txt")])
    if filename:
        output_file_var.set(filename)

def process_cipher():
    method = method_var.get()
    mode = mode_var.get()
    key = key_input.get()
    input_file = input_file_var.get()
    output_file = output_file_var.get()

    if not input_file or not output_file:
        messagebox.showwarning("Peringatan", "Silakan pilih file input dan output!")
        return
    if not key:
        messagebox.showwarning("Peringatan", "Silakan masukkan Shift (Caesar) atau Key (Vigenère)!")
        return

    try:
        with open(input_file, "r", encoding="utf-8") as f:
            text = f.read()
    except Exception as e:
        messagebox.showerror("Error", f"Gagal membaca file input:\n{e}")
        return

    if method == "Caesar":
        try:
            shift = int(key)
        except:
            messagebox.showerror("Error", "Shift untuk Caesar harus berupa angka!")
            return
        result = caesar_cipher(text, shift, mode)
    elif method == "Vigenère":
        result = vigenere_cipher(text, key, mode)
    else:
        result = "Metode tidak dikenali."

    try:
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(result)
    except Exception as e:
        messagebox.showerror("Error", f"Gagal menyimpan file output:\n{e}")
        return

    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, result)
    messagebox.showinfo("Berhasil", f"Proses {mode} dengan {method} Cipher selesai!")

root = tk.Tk()
root.title("Caesar & Vigenère Cipher (File)")
root.geometry("600x400")
root.resizable(False, False)

method_var = tk.StringVar(value="Caesar")
ttk.Label(root, text="Metode Cipher:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
ttk.Radiobutton(root, text="Caesar", variable=method_var, value="Caesar").grid(row=0, column=1)
ttk.Radiobutton(root, text="Vigenère", variable=method_var, value="Vigenère").grid(row=0, column=2)

mode_var = tk.StringVar(value="encrypt")
ttk.Label(root, text="Mode:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
ttk.Radiobutton(root, text="Encrypt", variable=mode_var, value="encrypt").grid(row=1, column=1)
ttk.Radiobutton(root, text="Decrypt", variable=mode_var, value="decrypt").grid(row=1, column=2)

input_file_var = tk.StringVar()
ttk.Label(root, text="File Input (.txt):").grid(row=2, column=0, sticky="w", padx=5, pady=5)
ttk.Entry(root, textvariable=input_file_var, width=40).grid(row=2, column=1)
ttk.Button(root, text="Browse", command=browse_input_file).grid(row=2, column=2)

output_file_var = tk.StringVar()
ttk.Label(root, text="File Output (.txt):").grid(row=3, column=0, sticky="w", padx=5, pady=5)
ttk.Entry(root, textvariable=output_file_var, width=40).grid(row=3, column=1)
ttk.Button(root, text="Browse", command=browse_output_file).grid(row=3, column=2)

ttk.Label(root, text="Shift / Key:").grid(row=4, column=0, sticky="w", padx=5, pady=5)
key_input = ttk.Entry(root)
key_input.grid(row=4, column=1, columnspan=2, sticky="we", padx=5, pady=5)

ttk.Button(root, text="Proses", command=process_cipher).grid(row=5, column=0, columnspan=3, pady=10)

ttk.Label(root, text="Hasil:").grid(row=6, column=0, sticky="nw", padx=5, pady=5)
output_text = tk.Text(root, height=10, width=70)
output_text.grid(row=6, column=1, columnspan=2, pady=5, padx=5)

root.mainloop()
