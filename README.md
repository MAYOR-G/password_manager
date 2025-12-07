# Simple Command-Line Password Manager

## Description:
A basic Python-based command-line password manager that securely stores and retrieves account credentials using symmetric encryption. It's designed for personal use to manage various passwords in a simple, accessible, and locally stored manner.

## Features:
*   **Symmetric Encryption:** Utilizes the `cryptography` library's `Fernet` module for strong encryption of passwords.
*   **Master Password Protection:** A user-defined master password (entered at runtime) is combined with a generated key to encrypt and decrypt stored credentials, adding an extra layer of security.
*   **Add New Passwords:** Easily add new account names and their corresponding passwords.
*   **View Stored Passwords:** Decrypt and display all stored account names and passwords.
*   **Local Storage:** All data (encryption key and encrypted passwords) is stored locally in `key.key` and `passwords.txt` files.

## How to Use:

### 1. Setup:
*   Ensure you have Python installed.
*   Install the `cryptography` library: `pip install cryptography`
*   The first time you run the script, an encryption key (`key.key`) will be generated. This file is crucial for decrypting your passwords, so keep it secure. (Note: The `write_key()` function is commented out in the provided code after the initial generation, so it won't overwrite an existing key).

### 2. Running the Application:
*   Execute the script from your terminal: `python password_manager.py`
*   You will be prompted to "Enter your password:". This is your *master password*. This password, combined with the `key.key` file, forms the complete encryption key. Remember this password, as it's essential for accessing your stored credentials.

### 3. Interaction:
*   The application will ask if you'd like to `add` a new password or `view` existing ones.
*   Type `add` and press Enter to input a new account name and password.
*   Type `view` and press Enter to see all your stored accounts and their decrypted passwords.
*   Type `q` and press Enter to quit the application.

## Visualization (Conceptual Flow):

```
User starts application
       |
       V
  Enter Master Password
       |
       V
   Load Encryption Key (from key.key)
       |
       V
Combine Master Password & Key to form final Encryption Key
       |
       V
  Choose Action: [Add] or [View]
   /        \
  V          V
[Add]      [View]
  |          |
  V          V
Input Account/Password  -> Encrypt & Store in passwords.txt
                               |
                               V
                           Read passwords.txt -> Decrypt & Display
```

## Energies & Motivations:

This project embodies the spirit of practical security and self-sufficiency. In an era where digital credentials are paramount, having a personal, offline tool to manage sensitive information offers peace of mind. The motivation behind this simple password manager is to provide users with a transparent and understandable mechanism for securing their data without relying on complex external services. It encourages basic cryptographic understanding and highlights the importance of a strong master password for protecting locally stored secrets. It's a foundational step towards building more robust security solutions.
