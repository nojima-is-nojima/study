import tkinter as tk


def encrypt(text, shift=3):
    result = ""
    for ch in text:
        if ch.isascii() and ch.isalpha():
            base = ord("A") if ch.isupper() else ord("a")
            result += chr((ord(ch) - base + shift) % 26 + base)
        else:
            result += ch
    return result


def decrypt(text, shift=3):
    result = ""
    for ch in text:
        if ch.isascii() and ch.isalpha():
            base = ord("A") if ch.isupper() else ord("a")
            result += chr((ord(ch) - base - shift) % 26 + base)
        else:
            result += ch
    return result


def do_encrypt():
    text = entry.get()
    try:
        s = int(shift_entry.get())
    except ValueError:
        s = 3
        shift_entry.delete(0, tk.END)
        shift_entry.insert(0, "3")
    encrypted = encrypt(text, s)
    result_label.config(text="暗号結果: " + encrypted)
    entry.delete(0, tk.END)
    entry.insert(0, encrypted)


def do_decrypt():
    text = entry.get()
    try:
        s = int(shift_entry.get())
    except ValueError:
        s = 3
        shift_entry.delete(0, tk.END)
        shift_entry.insert(0, "3")
    decrypted = decrypt(text, s)
    result_label.config(text="復号結果: " + decrypted)
    entry.delete(0, tk.END)
    entry.insert(0, decrypted)


def do_clear():
    entry.delete(0, tk.END)
    shift_entry.delete(0, tk.END)
    shift_entry.insert(0, "3")
    result_label.config(text="暗号結果: ")


def do_copy():
    text = result_label.cget("text")
    if "：" in text or ":" in text:
        # 全角半角どちらも対応
        sep = "：" if "：" in text else ":"
        text = text.split(sep, 1)[1].strip()
    root.clipboard_clear()
    root.clipboard_append(text)


root = tk.Tk()
root.title("暗号アプリ")

entry = tk.Entry(root, width=30)
entry.pack(padx=12, pady=8)
entry.bind("<Return>", lambda e: do_encrypt())
entry.focus()

shift_entry = tk.Entry(root, width=5)
shift_entry.insert(0, "3")
shift_entry.pack(pady=4)
# 暗号ボタン
button = tk.Button(root, text="暗号化", command=do_encrypt)
button.pack(pady=6)
# 復号ボタン
decrypt_button = tk.Button(root, text="復号化", command=do_decrypt)
decrypt_button.pack(pady=6)
# クリアボタン
clear_button = tk.Button(root, text="クリア", command=do_clear)
clear_button.pack(pady=4)
# コピーボタン
copy_button = tk.Button(root, text="結果をコピー", command=do_copy)
copy_button.pack(pady=4)

result_label = tk.Label(root, text="暗号結果:")
result_label.pack(padx=12, pady=8)

root.mainloop()
