import hashlib
from datetime import datetime
import math

class Block:
    def __init__(self, info, prev_hash=None, nums_of_zero=0):
        self.info = info
        self.prev_hash = prev_hash
        self.nonce = 0
        self.nums_of_zero = nums_of_zero
        self.time_stamp = datetime.now()
        self.hash = self.mine()

    def mine(self):
        while True:
            new_hash = self.calculate_hash()
            if self.is_valid(new_hash):
                break
            self.nonce += 1
        return new_hash

    def __str__(self):
        return (
            f"Block(\n"
            f"  info: {self.info}\n"
            f"  prev_hash: {self.prev_hash if self.prev_hash else None}\n"
            f"  nonce: {self.nonce}\n"
            f"  nums_of_zero: {self.nums_of_zero}\n"
            f"  time_stamp: {self.time_stamp}\n"
            f"  hash: {self.hash}\n"
            f")"
        )

    def calculate_hash(self):
        return hashlib.sha256(
            f"{self.info}{self.prev_hash}{self.nonce}{self.nums_of_zero}{self.time_stamp}".encode()
        ).digest()

    def is_valid(self, hash):
        num_bits = self.nums_of_zero
        important_bytes = hash[:math.ceil(num_bits / 8)]
        bits = ''.join(f'{byte:08b}' for byte in important_bytes)
        return bits.startswith('0' * num_bits)