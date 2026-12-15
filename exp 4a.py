class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LL:
    def __init__(self):
        self.head = None

    def display(self):
        temp = self.head
        if self.head is None:
            print("List is Empty")
            return

        while temp:
            print(temp.data, "-->", end=" ")
            temp = temp.next
