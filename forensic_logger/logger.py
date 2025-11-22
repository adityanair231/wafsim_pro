from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import hashlib, os

class ForensicLogger:
    def __init__(self, key):
        self.key = key
        self.last_hash = b'0' * 32

    def log(self, message):
        chained = hashlib.sha256(self.last_hash + message.encode()).digest()
        cipher = Cipher(algorithms.AES(self.key), modes.ECB())
        encryptor = cipher.encryptor()
        encrypted = encryptor.update(chained) + encryptor.finalize()
        self.last_hash = chained
        return encrypted