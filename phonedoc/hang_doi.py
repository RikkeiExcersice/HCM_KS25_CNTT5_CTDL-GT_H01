"""Mục 4.2 (Pha 1) và Mục 4.6 (Pha 2): hàng máy chờ kiểm tra của cửa hàng PhoneDoc.

Máy đến trước được kiểm tra trước. Mỗi phần tử trong hàng là mã bảo hành (chuỗi).
LinkedQueue lưu dữ liệu bằng các Node nối nhau (head, tail); không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    def __init__(self):
        self.head = None    # node đầu hàng (máy sắp được kiểm tra)
        self.tail = None    # node cuối hàng (máy vừa đến)
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def peek(self):
        """Có sẵn. Trả về giá trị ở đầu hàng, không lấy ra."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn. Trả về list các giá trị từ đầu đến cuối hàng (dùng khi chạy thử)."""
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
            new_node = Node(value)
            if self.head is None:
                self.head = new_node
                self.tail = new_node
            else:
                self.tail.next = new_node
                self.tail = new_node
            self._size += 1

    def dequeue(self):
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        removed_value = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return removed_value

    def size(self):
        return self._size


    def roi_hang(self, value):
            if self.head is None:
                return False

            if self.head.value == value:
                self.head = self.head.next
                if self.head is None:
                    self.tail = None
                self._size -= 1
                return True

            prev_node = self.head
            current_node = self.head.next

            while current_node is not None:
                if current_node.value == value:
                    prev_node.next = current_node.next
                    if current_node == self.tail:
                        self.tail = prev_node
                    self._size -= 1
                    return True
                prev_node = current_node
                current_node = current_node.next

            return False
