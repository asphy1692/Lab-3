class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        if not self.tail:
            self.tail = new_node

    def add_at_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def remove_from_beginning(self):
        if not self.head:
            raise ValueError("List is empty")
        data = self.head.data
        self.head = self.head.next
        if not self.head:
            self.tail = None
        return data

    def remove_from_end(self):
        if not self.head:
            raise ValueError("List is empty")
        if self.head == self.tail:
            data = self.head.data
            self.head = self.tail = None
            return data
        
        current = self.head

        while current.next.next:
            current = current.next
        data = self.tail.data
        self.tail = current
        self.tail.next = None
        return data

    def remove_at(self, index):
        if not self.head:
            raise ValueError("List is empty")
        if index < 0:
            raise ValueError("Index cannot be negative")
        if index == 0:
            return self.remove_from_beginning()

        current = self.head

        prev = None

        count = 0

        while current and count < index:
            prev = current
            current = current.next
            count += 1

        if not current:
            raise ValueError("Index out of range")

        data = current.data

        prev.next = current.next

        if not prev.next:
            self.tail = prev
        return data

    def __str__(self):
        if not self.head:
            return "[]"

        result = []

        current = self.head

        while current:
            result.append(str(current.data))
            current = current.next
        return "[" + " -> ".join(result) + "]"
    

if __name__ == "__main__":
    ll = LinkedList()
    print(f"Start:       {ll}")

    # 1. Test Add Methods
    ll.add_at_end(10)
    print(f"Add End 10:  {ll}")

    ll.add_at_end(20)
    print(f"Add End 20:  {ll}")

    ll.add_at_beginning(5)
    print(f"Add Beg 5:   {ll}")
    # Expected: [5 -> 10 -> 20]

    print(f"Head: {ll.head.data}, Tail: {ll.tail.data}")

    # 2. Test Remove Methods
    removed = ll.remove_from_beginning()
    print(f"Remove Beg:  {removed}, List: {ll}")
    # Expected: removed 5, List: [10 -> 20]

    removed = ll.remove_from_end()
    print(f"Remove End: {removed}, List: {ll}")
    # Expected: removed 20, List: [10]

    # 3. Test Remove At Index
    ll.add_at_end(30)
    ll.add_at_end(40)
    print(f"Add End 30,40: {ll}")

    removed = ll.remove_at(1)
    print(f"Remove At 1: {removed}, List: {ll}")
    # Expected: removed 30, List: [10 -> 40]

    try:
        ll.remove_at(5)
    except ValueError as e:
        print(f"Error: {e}")  # Expected: Index out of range
    try:
        ll.remove_at(-1)
    except ValueError as e:
        print(f"Error: {e}")  # Expected: Index cannot be negative
    # Final State
    print(f"Final List: {ll}")
    # Expected: Final List: [10 -> 40]
    print(f"Head: {ll.head.data}, Tail: {ll.tail.data}")
    