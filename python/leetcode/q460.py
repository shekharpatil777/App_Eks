from collections import defaultdict


class Node:
    def __init__(self, key: int = 0, val: int = 0):
        self.key = key
        self.val = val
        self.freq = 1
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = Node()  # dummy head (most recently used)
        self.tail = Node()  # dummy tail (least recently used)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0

    def add_to_head(self, node: Node) -> None:
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node
        self.size += 1

    def remove(self, node: Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev
        self.size -= 1

    def pop_tail(self) -> Node | None:
        if self.size == 0:
            return None
        node = self.tail.prev
        self.remove(node)
        return node


class LFUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.min_freq = 0
        self.key_to_node = {}
        self.freq_to_list = defaultdict(DoublyLinkedList)

    def _update_freq(self, node: Node) -> None:
        old_freq = node.freq
        self.freq_to_list[old_freq].remove(node)

        if old_freq == self.min_freq and self.freq_to_list[old_freq].size == 0:
            self.min_freq += 1

        node.freq += 1
        self.freq_to_list[node.freq].add_to_head(node)

    def get(self, key: int) -> int:
        if key not in self.key_to_node:
            return -1
        node = self.key_to_node[key]
        self._update_freq(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if self.capacity == 0:
            return

        if key in self.key_to_node:
            node = self.key_to_node[key]
            node.val = value
            self._update_freq(node)
            return

        if len(self.key_to_node) >= self.capacity:
            evicted = self.freq_to_list[self.min_freq].pop_tail()
            del self.key_to_node[evicted.key]

        new_node = Node(key, value)
        self.key_to_node[key] = new_node
        self.freq_to_list[1].add_to_head(new_node)
        self.min_freq = 1