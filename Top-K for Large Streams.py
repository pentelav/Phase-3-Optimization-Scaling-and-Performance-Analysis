# Count-Min Sketch is based on a width x depth matrix, in which many hash functions are applied to hash items into the matrix. 
# The number of the item is added into the matrix when it is added. 
# The estimate technique provides the approximation to the frequency of an item by examining the minimum value of the frequency of several hash functions, which is a rapid and memory-efficient method of estimating item frequencies.

from collections import defaultdict

class CountMinSketch:
    def __init__(self, width, depth):
        self.width = width
        self.depth = depth
        self.table = [[0] * width for _ in range(depth)]  # Initializing the hash table

    def _hash(self, item, i):
        # Generating hash values for each item using different hash functions
        return hash(item + str(i)) % self.width

    def add(self, item):
        # Adding an item to the Count-Min Sketch by incrementing its hash table values
        for i in range(self.depth):
            self.table[i][self._hash(item, i)] += 1

    def estimate(self, item):
        # Estimating the frequency of an item by checking the minimum value from all hash functions
        return min(self.table[i][self._hash(item, i)] for i in range(self.depth))

# Example usage
cms = CountMinSketch(100, 5)  # Creating a Count-Min Sketch with width 100 and depth 5
cms.add("apple")  # Adding "apple" to the Count-Min Sketch
cms.add("banana")  # Adding "banana" to the Count-Min Sketch
print(cms.estimate("apple"))  # Estimating the frequency of "apple"
