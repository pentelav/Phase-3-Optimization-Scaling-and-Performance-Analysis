# Adopts a Top-K data structure which maintains the top K most frequent entries with a Counter in collections module. 
# The add method will add a item to the counter and the top will give the most frequent items. 
# In case the amount of items is greater than twice the number of K, then the most infrequent items will be eliminated to preserve the K most frequent items.

from collections import Counter

class TopK:
    def __init__(self, k):
        # Initializing the Top-K structure with a specified size and an empty Counter to store the items' counts
        self.k = k
        self.data = Counter()  # Using Counter to store items and their frequencies

    def add(self, item, count=1):
        # Adding an item to the Counter, increasing its count by the specified amount
        self.data[item] += count
        # Ensuring the Counter only retains the top K most frequent items
        if len(self.data) > self.k * 2:
            # Trimming the Counter to keep only the top K most common items
            self.data = Counter(dict(self.data.most_common(self.k)))

    def top(self):
        # Returning the top K most frequent items as a list of tuples (item, frequency)
        return self.data.most_common(self.k)

# Example usage
top_k = TopK(3)  # Creating a Top-K structure to store the top 3 most frequent items
top_k.add("apple")  # Adding "apple" to the Top-K structure
top_k.add("banana")  # Adding "banana" to the Top-K structure
top_k.add("apple")  # Adding another "apple", increasing its frequency
top_k.add("orange")  # Adding "orange" to the Top-K structure
print(top_k.top())  # Printing the top 3 most frequent items
