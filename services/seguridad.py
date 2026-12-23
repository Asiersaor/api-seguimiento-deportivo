from pwdlib import PasswordHash

hashing = PasswordHash.recommended()

def hashear_password(password: str) -> str:
    return hashing.hash(password)

def verificar_password(password: str, password_hash: str) -> bool:
    return hashing.verify(password, password_hash)