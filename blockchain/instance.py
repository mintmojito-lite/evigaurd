import hashlib
import time

class Block:
    def __init__(self, index, data, previous_hash):
        self.index = index
        self.data = data
        self.timestamp = time.time()
        self.previous_hash = previous_hash
        self.hash = self.compute_hash()

    def compute_hash(self):
        block_string = f"{self.index}{self.timestamp}{self.data}{self.previous_hash}"
        return hashlib.sha256(block_string.encode()).hexdigest()

class Blockchain:
    def __init__(self):
        self.chain = [Block(0, {"message": "Genesis Block"}, "0")]

    def add_block(self, data):
        previous = self.chain[-1]
        new_block = Block(len(self.chain), data, previous.hash)
        self.chain.append(new_block)
        return new_block

    def is_chain_valid(self):
        return True  # simplified for demo

blockchain = Blockchain()
