import random
import json
import os

USED_POSITIONS_FILE = "used_positions.json"
CIPHERTEXT_FILE = "ciphertext.txt"


class BookCipher:
    def __init__(self, book_text):
        self.book = book_text
        self.index = {}
        self.used_positions = set()
        self._build_index()
        self._load_used_positions()

    def _build_index(self):
        for i, ch in enumerate(self.book):
            self.index.setdefault(ch, []).append(i)

    def _load_used_positions(self):
        if os.path.exists(USED_POSITIONS_FILE):
            with open(USED_POSITIONS_FILE, "r") as f:
                self.used_positions = set(json.load(f))

    def _save_used_positions(self):
        with open(USED_POSITIONS_FILE, "w") as f:
            json.dump(list(self.used_positions), f)

    def encrypt(self, plaintext):
        ciphertext = []

        for ch in plaintext:
            if ch not in self.index:
                raise ValueError(f"Character '{ch}' not found in book")

            choices = [
                pos for pos in self.index[ch]
                if pos not in self.used_positions
            ]

            if not choices:
                raise ValueError(
                    f"No unused positions left for character '{ch}'"
                )

            pos = random.choice(choices)
            self.used_positions.add(pos)
            ciphertext.append(pos)

        self._save_used_positions()
        return ciphertext

    def decrypt(self, ciphertext):
        return "".join(self.book[pos] for pos in ciphertext)


# ==========================
# MAIN PROGRAM
# ==========================

if __name__ == "__main__":

    # Load the secret book key
    with open(
        r"C:\Users\Martin\Programming\Groupchatproject\encrypter\secret_book.txt",
        "r",
        encoding="utf-8"
    ) as f:
        book = f.read()

    cipher = BookCipher(book)

    # --- LOOP until valid input ---
    while True:
        mode = input("Encrypt or Decrypt? (e/d): ").strip().lower()
        if mode in ("e", "d"):
            break
        print("Invalid input. Please enter 'e' for encrypt or 'd' for decrypt.\n")
    # --- PROCESS ---
    if mode == "e":
        message = input("Enter message to encrypt: ")

        encrypted = cipher.encrypt(message)

        print("\nCiphertext:")
        print(encrypted)

        # Save ciphertext
        with open(CIPHERTEXT_FILE, "w") as f:
            f.write(" ".join(map(str, encrypted)))

        print("\nCiphertext saved to ciphertext.txt")
        input("Press any button to exit program")

    elif mode == "d":
        if not os.path.exists(CIPHERTEXT_FILE):
            print("No ciphertext found! Encrypt something first.")
        else:
            with open(CIPHERTEXT_FILE, "r") as f:
                encrypted = list(map(int, f.read().split()))

            decrypted = cipher.decrypt(encrypted)
            print("\nDecrypted message:")
            print(decrypted)
