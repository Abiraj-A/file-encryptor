import os
import base64
from cryptography.fernet import Fernet
import hashlib

def generate_key(password):
    key = hashlib.sha256(password.encode()).digest()
    return base64.urlsafe_b64encode(key)

def encrypt_file(filename, password):
    key = generate_key(password)
    fernet = Fernet(key)

    with open(filename, "rb") as file:
        data = file.read()

    encrypted = fernet.encrypt(data)

    with open(filename + ".enc", "wb") as file:
        file.write(encrypted)

    print("File encrypted successfully!")

def decrypt_file(filename, password):
    key = generate_key(password)
    fernet = Fernet(key)

    with open(filename, "rb") as file:
        data = file.read()

    decrypted = fernet.decrypt(data)

    with open("decrypted_" + filename.replace(".enc",""), "wb") as file:
        file.write(decrypted)

    print("File decrypted successfully!")

choice = input("Encrypt or Decrypt (e/d): ").lower()

if choice == "e":
    file = input("Enter file name: ")
    pwd = input("Enter password: ")
    encrypt_file(file, pwd)

elif choice == "d":
    file = input("Enter encrypted file name: ")
    pwd = input("Enter password: ")
    decrypt_file(file, pwd)

else:
    print("Invalid option")