# Шифр Цезаря

uk_lower = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
uk_upper = uk_lower.upper()
en_lower = "abcdefghijklmnopqrstuvwxyz"
en_upper = en_lower.upper()

def caesar_shift_char(ch, shift):
    if ch in uk_lower:
        idx = uk_lower.index(ch)
        return uk_lower[(idx + shift) % len(uk_lower)]
    if ch in uk_upper:
        idx = uk_upper.index(ch)
        return uk_upper[(idx + shift) % len(uk_upper)]
    if ch in en_lower:
        idx = en_lower.index(ch)
        return en_lower[(idx + shift) % len(en_lower)]
    if ch in en_upper:
        idx = en_upper.index(ch)
        return en_upper[(idx + shift) % len(en_upper)]
    return ch


def caesar_encrypt(text, shift):
    return "".join(caesar_shift_char(ch, shift) for ch in text)


def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)

if __name__ == '__main__':
    sample_uk = "Приклад: Це тест шифру Цезаря."
    sample_en = "An example: Caesar cipher test."

    enc_uk = caesar_encrypt(sample_uk, 3)
    enc_en = caesar_encrypt(sample_en, 5)

    dec_uk = caesar_decrypt(enc_uk, 3)
    dec_en = caesar_decrypt(enc_en, 5)

    print("Приклади:")
    print("1. Українською:", sample_uk)
    print("Зашифровано (зсув на 3):", enc_uk)
    print("Розшифровано:", dec_uk)
    print()
    print("2. Англійською:", sample_en)
    print("Зашифровано (зсув на 5):", enc_en)
    print("Розшифровано:", dec_en)
