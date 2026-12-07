import bcrypt

def generateHashPassword(password):

    password_bytes = password.encode('utf-8')

    hashed_password = bcrypt.hashpw(
        password_bytes,
        bcrypt.gensalt()
    )

    return hashed_password.decode('utf-8')

def verifyHashPassword(password, hash_password):

    return bcrypt.checkpw(
        password.encode('utf-8'),
        hash_password.encode('utf-8')
    )
