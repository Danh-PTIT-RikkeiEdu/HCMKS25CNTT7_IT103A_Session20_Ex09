"""Nghiên cứu mở rộng: so sánh insort trên một list và danh sách chia khối nhỏ (như ý tưởng SortedList)."""
from bisect import bisect_right, insort
import random
import timeit


class SimpleBlockList:
    """Danh sách sắp xếp tăng dần bằng cách chia thành các khối nhỏ."""

    def __init__(self, block_size=256):
        self.block_size = block_size
        self.blocks = []
        self.maxes = []

    def add(self, value):
        if not self.blocks:
            self.blocks.append([value])
            self.maxes.append(value)
            return

        pos = bisect_right(self.maxes, value)
        if pos == len(self.blocks):
            pos -= 1
            self.blocks[pos].append(value)
            self.maxes[pos] = value
        else:
            insort(self.blocks[pos], value)

        # Tách đôi khối khi vượt quá kích thước giới hạn
        if len(self.blocks[pos]) > self.block_size * 2:
            block = self.blocks[pos]
            mid = len(block) // 2
            left_block = block[:mid]
            right_block = block[mid:]
            self.blocks[pos] = left_block
            self.blocks.insert(pos + 1, right_block)
            self.maxes[pos] = left_block[-1]
            self.maxes.insert(pos + 1, right_block[-1])

    def to_list(self):
        res = []
        for i in range(len(self.blocks)):
            res.extend(self.blocks[i])
        return res


def run_study(n=50000):
    rng = random.Random(20)
    values = [rng.randint(1, 1000000) for _ in range(n)]

    t1 = timeit.default_timer()
    arr = []
    for i in range(len(values)):
        insort(arr, values[i])
    ms_insort = round((timeit.default_timer() - t1) * 1000, 1)

    t2 = timeit.default_timer()
    blocked = SimpleBlockList()
    for i in range(len(values)):
        blocked.add(values[i])
    ms_blocked = round((timeit.default_timer() - t2) * 1000, 1)

    print("So phan tu:", n)
    print("Cung ket qua:", arr == blocked.to_list())
    print("insort     :", ms_insort, "ms")
    print("chia khoi  :", ms_blocked, "ms")


if __name__ == "__main__":
    run_study()
