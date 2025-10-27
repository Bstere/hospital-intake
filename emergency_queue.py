class Patient:
    def __init__(self, name: str, urgency: int):
        #urgency has to bbe between 1 (most urgent) and 10 (least urgent)
        if not isinstance(urgency, int) or not (1 <= urgency <= 10):
            raise ValueError("urgency must be an int between 1 and 10")
        self.name = name
        self.urgency = urgency

    def __repr__(self):
        return f"Patient(name={self.name!r}, urgency={self.urgency})"


class MinHeap:
    def __init__(self):
        self.data = []  #0 will always hold the most critically urgent patient

    def print_heap(self):
        print("Current Queue:")
        for p in self.data:
            print(f"- {p.name} ({p.urgency})")

    def heapify_up(self, index: int):
        while index > 0:
            parent = (index - 1) // 2
            if self.data[index].urgency < self.data[parent].urgency:
                self.data[index], self.data[parent] = self.data[parent], self.data[index]
                index = parent
            else:
                break

    def heapify_down(self, index: int):
        n = len(self.data)
        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            smallest = index

            if left < n and self.data[left].urgency < self.data[smallest].urgency:
                smallest = left
            if right < n and self.data[right].urgency < self.data[smallest].urgency:
                smallest = right

            if smallest != index:
                self.data[index], self.data[smallest] = self.data[smallest], self.data[index]
                index = smallest
            else:
                break

    def insert(self, patient: Patient):
        self.data.append(patient)
        self.heapify_up(len(self.data) - 1)

    def peek(self):
        return self.data[0] if self.data else None

    def remove_min(self):
        if not self.data:
            return None
        if len(self.data) == 1:
            return self.data.pop()
        min_patient = self.data[0]
        self.data[0] = self.data.pop()
        self.heapify_down(0)
        return min_patient


#Tests
if __name__ == "__main__":
    heap = MinHeap()
    heap.insert(Patient("Jordan", 3))
    heap.insert(Patient("Taylor", 1))
    heap.insert(Patient("Avery", 5))

    heap.print_heap()
    #Expecting
    #Current Queue
    # - Taylor (1)
    # - Jordan (3)
    # - Avery (5)

    next_up = heap.peek()
    if next_up:
        print(next_up.name, next_up.urgency)  #Taylor 1

    served = heap.remove_min()
    print("Served:", served.name)  #Taylor
    heap.print_heap()
    #Now
    # Current Queue:
    # - Jordan (3)
    # - Avery (5)

