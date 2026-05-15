import hashlib


def hash_password_sha256_salt(password: str) -> dict:
    """
    НЕ ИСПОЛЬЗУЙТЕ ЭТО В ПРОДАКШЕНЕ!
    Только для демонстрации концепции соли + SHA.
    """
    # Генерируем случайную соль (16 байт = 128 бит)
    salt = settings.

    # Добавляем соль к паролю (конкатенация)
    salted_password = password.encode('utf-8') + salt

    # Хэшируем SHA-256
    hash_obj = hashlib.sha256(salted_password)
    password_hash = hash_obj.digest()

    # Возвращаем соль и хеш (оба нужно хранить в БД)
    return {
        'salt': base64.b64encode(salt).decode('utf-8'),
        'hash': base64.b64encode(password_hash).decode('utf-8')
    }