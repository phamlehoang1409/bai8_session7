BOOKED = ["A3", "A4", "C5", "C6", "C7", "E1"]


def make_hall(rows, cols):
    if type(rows) is not int or type(cols) is not int:
        raise ValueError("Kích thước phòng không hợp lệ")
    if rows < 1 or rows > 26 or cols < 1 or cols > 30:
        raise ValueError("Kích thước phòng không hợp lệ")
    hall = []
    for _ in range(rows):
        hall.append(["."] * cols)
    return hall


def make_sample_hall():
    hall = make_hall(5, 10)
    for seat in BOOKED:
        book(hall, seat)
    return hall


def render(hall):
    lines = [f"{chr(65 + r)}  " + " ".join(row) for r, row in enumerate(hall)]
    return "\n".join(lines + ["   " + "MÀN HÌNH".center(2 * len(hall[0]) - 1, "=")])


def parse_seat(hall, text):
    s = text.strip().upper()
    if len(s) < 2 or not ("A" <= s[0] <= "Z"):
        raise ValueError("Ghế không hợp lệ")
    for ch in s[1:]:
        if not ("0" <= ch <= "9"):
            raise ValueError("Ghế không hợp lệ")
    r = ord(s[0]) - ord("A")
    c = int(s[1:]) - 1
    if r < 0 or r >= len(hall) or c < 0 or c >= len(hall[0]):
        raise ValueError("Ghế ngoài phòng chiếu")
    return r, c


def book(hall, text):
    r, c = parse_seat(hall, text)
    name = text.strip().upper()
    if hall[r][c] == "X":
        raise ValueError(f"Ghế {name} đã có người đặt")
    hall[r][c] = "X"
    return name


def cancel(hall, text):
    r, c = parse_seat(hall, text)
    name = text.strip().upper()
    if hall[r][c] == ".":
        raise ValueError(f"Ghế {name} chưa được đặt")
    hall[r][c] = "."
    return name


def free_count(hall):
    free = 0
    total = 0
    for row in hall:
        for seat in row:
            total += 1
            if seat == ".":
                free += 1
    return free, total


def find_block(hall, k):
    if k <= 0:
        return None
    for r in range(len(hall)):
        streak = 0
        for c in range(len(hall[r])):
            if hall[r][c] == ".":
                streak += 1
                if streak == k:
                    row_char = chr(65 + r)
                    return f"{row_char}{c - k + 2}", f"{row_char}{c + 1}"
            else:
                streak = 0
    return None
