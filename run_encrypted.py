"""
run_encrypted.py — Decrypts an encrypted .py.enc file IN MEMORY and runs it directly.
The plaintext source code is never written to disk.

Usage:
    python run_encrypted.py <encrypted_file> <key_file> [script args...]

Example:
    python run_encrypted.py sample.py.enc secret.key
"""

import os
import sys
from cryptography.fernet import Fernet, InvalidToken


def load_key(key_file: str) -> bytes:
    with open(key_file, "rb") as f:
        return f.read().strip()


def run_encrypted_file(encrypted_file: str, key_file: str, script_args=()) -> None:
    try:
        key = load_key(key_file)
        with open(encrypted_file, "rb") as f:
            encrypted_data = f.read()
    except OSError as e:
        sys.exit(f"ERROR: Cannot read file: {e}")

    try:
        fernet = Fernet(key)
    except ValueError:
        sys.exit(f"ERROR: '{key_file}' is not a valid key.")

    try:
        decrypted_code = fernet.decrypt(encrypted_data).decode("utf-8")
    except InvalidToken:
        print("ERROR: Decryption failed. Wrong key or corrupted/tampered file.")
        sys.exit(1)

    # Execute the decrypted code directly in memory.
    # A fresh globals dict makes it behave like running as __main__.
    exec_globals = {"__name__": "__main__", "__file__": encrypted_file}
    # Make the script see its own arguments and import from its own folder.
    sys.argv = [encrypted_file, *script_args]
    sys.path[0] = os.path.dirname(os.path.abspath(encrypted_file))
    exec(compile(decrypted_code, encrypted_file, "exec"), exec_globals)


def main():
    if len(sys.argv) < 3:
        print("Usage: python run_encrypted.py <encrypted_file> <key_file> [script args...]")
        sys.exit(1)

    encrypted_file = sys.argv[1]
    key_file = sys.argv[2]
    run_encrypted_file(encrypted_file, key_file, sys.argv[3:])


if __name__ == "__main__":
    main()