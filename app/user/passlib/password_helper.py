from passlib.context import CryptContext

context = CryptContext(schemes=["sha512_crypt"])


def password_encode(password):
    return context.hash(password)


def is_valid_password(password,hash_password):
    return context.verify(password, hash_password)



