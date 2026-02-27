from cryptography.fernet import Fernet

key = b'oMOuo6bSJZYU3XXrIB_ZcYn9be2UX9BIpfvTg-OuQ8w='

fernet = Fernet(key)

def encrypt(value):
    return fernet.encrypt(value.encode()).decode()

def decrypt(value):
    return fernet.decrypt(value.encode()).decode()