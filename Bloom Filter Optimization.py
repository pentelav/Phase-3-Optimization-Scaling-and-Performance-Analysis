# Adopts a Bloom Filter, a data structure in membership testing that is probabilistic. 
# It works based on several hash functions to assign the items to the positions in a bit array, which enables space-effective checking of the presence of an item, but there is a likelihood of false positives.

import hashlib

class BloomFilter:
    def __init__(self, size=1000, hash_count=3):
        # Initializing the Bloom filter with a specified bit array size and number of hash functions
        self.size = size
        self.hash_count = hash_count
        self.bit_array = [0] * size  # Initializing the bit array with zeros

    def _hashes(self, item):
        # Generating multiple hash values for the given item using MD5 and applying modulo to fit within the bit array size
        return [
            int(hashlib.md5(f"{item}{i}".encode()).hexdigest(), 16) % self.size
            for i in range(self.hash_count)  # Iterating for the number of hash functions
        ]

    def add(self, item):
        # Adding the item to the Bloom filter by setting the corresponding bits in the bit array
        for h in self._hashes(item):  # Iterating through the generated hash values
            self.bit_array[h] = 1  # Setting the bit at the hashed position to 1

    def contains(self, item):
        # Checking if the item might be present in the Bloom filter by verifying if all corresponding bits are set
        return all(self.bit_array[h] for h in self._hashes(item))  # Returning True if all bits are set to 1

# Example usage
bf = BloomFilter()  # Creating an instance of the Bloom filter
bf.add("apple")  # Adding the item "apple" to the Bloom filter
print(bf.contains("apple"))  # Checking if "apple" is in the Bloom filter 
print(bf.contains("banana"))  # Checking if "banana" is in the Bloom filter 
