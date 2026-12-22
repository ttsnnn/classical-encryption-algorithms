# Classical Encryption Algorithms

A Python laboratory project implementing two classical encryption algorithms: the Caesar cipher and the Vigenère cipher.

Both implementations support Ukrainian and English alphabets, preserve letter case, and leave spaces, punctuation, and digits unchanged.

## Technologies

- Python 3

## Implemented Algorithms

### Caesar Cipher

A classical substitution cipher that shifts each letter by a fixed number of positions within its respective alphabet.

**Functions:**
- `caesar_shift_char(ch, shift)` — shifts a single character.
- `caesar_encrypt(text, shift)` — encrypts a text using the specified shift.
- `caesar_decrypt(text, shift)` — decrypts an encrypted text using the reverse shift.

**Features:**
- Ukrainian and English alphabet support.
- Uppercase and lowercase letter preservation.
- Configurable shift value.
- Preservation of spaces, punctuation, and digits.

### Vigenère Cipher

A polyalphabetic substitution cipher in which the shift applied to each letter depends on the corresponding character of a keyword.

**Functions:**
- `get_alphabet(ch)` — determines whether a character belongs to the Ukrainian or English alphabet.
- `get_key_shift(key_ch, alphabet_type)` — calculates the numerical shift based on a keyword character.
- `vigenere(text, key, encrypt=True)` — encrypts or decrypts a text using the Vigenère cipher.

**Features:**
- Ukrainian and English alphabet support.
- Keyword-based encryption and decryption.
- Preservation of letter case.
- Preservation of spaces, punctuation, and digits.

## Project Structure

```text
classical-encryption-algorithms/
├── caesar_cipher.py
├── vigenere_cipher.py
└── README.md
```

## Running the Project

1. Install Python 3.
2. Clone the repository:

   ```bash
   git clone https://github.com/ttsnnn/classical-encryption-algorithms.git
   ```

3. Navigate to the project directory.
4. Run either algorithm:

   ```bash
   python caesar_cipher.py
   ```

   ```bash
   python vigenere_cipher.py
   ```

Both scripts contain demonstration examples for Ukrainian and English text, including encryption and decryption.

## Academic Context

Developed as part of a university laboratory assignment to practice implementing classical encryption algorithms and working with string processing in Python.
