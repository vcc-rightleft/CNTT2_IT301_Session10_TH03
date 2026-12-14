class LinkedStack:
    def __init__(self):
        self.head = None
        self._size = 0

    def push(self, value):
        self.head = Node(value, self.head)
        self._size += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")

        value = self.head.value
        self.head = self.head.next
        self._size -= 1
        return value

    def peek(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")

        return self.head.value

    def is_empty(self):
        return self.head is None

    def size(self):
        return self._size


def check_template(text):
    stack = LinkedStack()
    quote_pos = None

    for pos, char in enumerate(text, 1):

        # Xử lý dấu nháy kép
        if char == '"':
            if quote_pos is None:
                quote_pos = pos
            else:
                quote_pos = None
            continue

        # Bỏ qua ký tự trong nháy kép
        if quote_pos is not None:
            continue

        # Gặp ngoặc mở
        if char in PAIRS.values():
            stack.push((char, pos))

        # Gặp ngoặc đóng
        elif char in PAIRS:
            if stack.is_empty():
                return f"Vị trí {pos}: dấu '{char}' không có dấu mở"

            opening, opening_pos = stack.peek()

            if opening != PAIRS[char]:
                return f"Vị trí {pos}: dấu '{char}' không khớp với '{opening}' ở vị trí {opening_pos}"

            stack.pop()

    # Kiểm tra nháy kép chưa đóng
    if quote_pos is not None:
        return f"Vị trí {quote_pos}: dấu nháy kép chưa được đóng"

    # Kiểm tra ngoặc chưa đóng
    if not stack.is_empty():
        opening, opening_pos = stack.peek()
        return f"Vị trí {opening_pos}: dấu '{opening}' chưa được đóng"

    return None


def is_balanced(text):
    return check_template(text) is None


def add_template(templates, text):
    text = clean(text)
    error = check_template(text)

    if error is not None:
        raise ValueError(error)

    templates.append(text)
    return text