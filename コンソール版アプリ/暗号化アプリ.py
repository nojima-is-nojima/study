def encrypt(text, shift=3):
    result = ""
    for ch in text:
        if ch.isalpha():
            base = ord("A") if ch.isupper() else ord("a")
            result += chr((ord(ch) - base + shift) % 26 + base)
        else:
            result += ch
    return result


def decrypt(text, shift=3):
    result = ""
    for ch in text:
        if ch.isalpha():
            base = ord("A") if ch.isupper() else ord("a")
            result += chr((ord(ch) - base - shift) % 26 + base)
        else:
            result += ch
    return result


msg = input("暗号化したい文字を入力してね: ")
encrypted = encrypt(msg)
print("暗号結果:", encrypted)
decrypted = decrypt(encrypted)
print("復号結果:", decrypted)
