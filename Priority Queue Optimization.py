# Uses the heapq library of Python to implement a Priority Queue. 
# The priority queue waits on the elements with a priority value attached to them and priority queue ensures that the most priority element is at the first position. 
# The decrease key technique is used to modify the priority of an item in the queue and a rebalancing of the queue occurs after this modification.

import heapq

class PriorityQueue:
    def __init__(self):
        # Initializing the priority queue as an empty list
        self.queue = []

    def push(self, item, priority):
        # Pushing an item with its priority into the heap 
        heapq.heappush(self.queue, (priority, item))

    def pop(self):
        # Popping the item with the lowest priority 
        if self.queue:
            return heapq.heappop(self.queue)[1]  # Returning only the item, not the priority
        return None  # Returning None if the queue is empty

    def decrease_key(self, item, new_priority):
        # Decreasing the priority of an existing item in the queue
        for i, (priority, current_item) in enumerate(self.queue):
            if current_item == item:
                self.queue[i] = (new_priority, item)  # Updating the item's priority
                heapq.heapify(self.queue)  # Rebalancing the heap after the priority change

# Example usage
pq = PriorityQueue()  # Creating a new priority queue
pq.push("A", 2)  # Pushing item "A" with priority 2
pq.push("B", 1)  # Pushing item "B" with priority 1
pq.decrease_key("A", 0)  # Lowering the priority of "A" to 0
print(pq.pop())  # Popping and printing the item with the highest priority 
