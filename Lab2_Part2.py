# Шифр Віженера

uk_lower = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
uk_upper = uk_lower.upper()
en_lower = "abcdefghijklmnopqrstuvwxyz"
en_upper = en_lower.upper()

def get_alphabet(ch):
    if ch in uk_lower or ch in uk_upper:
        return uk_lower if ch.islower() else uk_upper
    elif ch in en_lower or ch in en_upper:
        return en_lower if ch.islower() else en_upper
    return None

def get_key_shift(key_ch, alphabet_type):
    if alphabet_type in ("uk_lower", "uk_upper"):
        base = uk_lower
    else:
        base = en_lower
    key_ch = key_ch.lower()
    if key_ch in base:
        return base.index(key_ch)
    return 0

def vigenere(text, key, encrypt=True):
    result = []
    key = key.lower()
    key_len = len(key)
    j = 0

    for ch in text:
        alphabet = get_alphabet(ch)
        if not alphabet:
            result.append(ch)
            continue

        is_ukrainian = ch.lower() in uk_lower
        shift = get_key_shift(key[j % key_len], "uk_lower" if is_ukrainian else "en_lower")
        j += 1

        if not encrypt:
            shift = -shift

        idx = alphabet.index(ch)
        new_idx = (idx + shift) % len(alphabet)
        result.append(alphabet[new_idx])
    return "".join(result)

if __name__ == "__main__":
    text_uk = "Приклад шифр Віженера!"
    key_uk = "ключ"
    encrypted_uk = vigenere(text_uk, key_uk, True)
    decrypted_uk = vigenere(encrypted_uk, key_uk, False)

    text_en = "Example: HELLO WORLD"
    key_en = "KEY"
    encrypted_en = vigenere(text_en, key_en, True)
    decrypted_en = vigenere(encrypted_en, key_en, False)

    print("Приклади:")
    print(f"1. Українською: {text_uk}")
    print(f"Ключ: {key_uk}")
    print(f"Зашифровано: {encrypted_uk}")
    print(f"Розшифровано: {decrypted_uk}\n")

    print(f"2. Англійською: {text_en}")
    print(f"Ключ: {key_en}")
    print(f"Зашифровано: {encrypted_en}")
    print(f"Розшифровано: {decrypted_en}")