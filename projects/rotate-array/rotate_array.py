class Node:
    def __init__(self, index):
        self.index = index
        self.next = None


def reverse_range(nums, start, end):
    # A two-node linked structure holds the two index pointers.
    left = Node(start)
    left.next = Node(end)
    right = left.next

    while left.index < right.index:
        temp = nums[left.index]
        nums[left.index] = nums[right.index]
        nums[right.index] = temp
        left.index += 1
        right.index -= 1


def rotate(nums, k):
    n = len(nums)
    if n < 2:
        return

    k = k % n
    if k == 0:
        return

    reverse_range(nums, 0, n - 1)
    reverse_range(nums, 0, k - 1)
    reverse_range(nums, k, n - 1)


def test(nums, k, expected):
    original = nums
    rotate(nums, k)
    print(nums)
    assert nums is original
    assert nums == expected


test([1, 2, 3, 4, 5, 6, 7], 3, [5, 6, 7, 1, 2, 3, 4])
test([-1, -100, 3, 99], 2, [3, 99, -1, -100])
test([], 3, [])
test([9], 12, [9])
test([1, 2, 3, 4], 6, [3, 4, 1, 2])
test([1, 2, 3], 0, [1, 2, 3])
print('All tests passed!')
