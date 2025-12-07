from cryptography.fernet import Fernet

'''
def write_key():
    key = Fernet.generate_key()
    with open("key.key", "wb") as key_file:
        key_file.write(key)

write_key()'''



def load_key():
    file = open("key.key", "rb")
    key = file.read()
    file.close()
    return key

# write_key()  # Uncomment this line only the first time to generate the key
pwd = input("Enter your password: ")

key = load_key() + pwd.encode()
fernet = Fernet(key)


def view():
    with open("passwords.txt", "r") as f:
        for line in f.readlines():
            data = line.rstrip()
            user, passw = data.split("|")
            print("Account:", user, "| Password:", fernet.decrypt(passw.encode()).decode())



def add():
    name = input("Account Name: ")
    password = input("Password: ")

    with open("passwords.txt", "a") as f:
        f.write(name + "|" + fernet.encrypt(password.encode()).decode() + "\n")

while True:
    mode = input("Would you like to add a new password or view existing ones? (add/view)press q to quit: ").lower()
    if mode == "q":
        break

    if mode == "view":
        view()
    elif mode == "add":
        add()
    else:
        print("Invalid mode selected.")
        continue