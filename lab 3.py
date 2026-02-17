from collections import deque

def is_balanced(some_string):
    stack = []
    matching_pairs = {
        ')': '(',
        ']': '[',
        '}': '{'
    }

    for char in some_string:
        if char in '([{':
            stack.append(char)
        elif char in ')]}':
            if not stack:
                return False
            top = stack.pop()
            if top != matching_pairs[char]:
                return False

    return len(stack) == 0


def convert_to_binary(some_int):
    if some_int == 0:
        return "0"

    q = deque()

    while some_int > 0:
        remainder = some_int % 2
        q.appendleft(str(remainder))
        some_int //= 2

    return ''.join(q)


def convert_to_int(some_binary):
    result = 0
    power = 0

    for digit in reversed(some_binary):
        if digit not in ('0', '1'):
            raise ValueError("Input must be a binary string.")
        result += int(digit) * (2 ** power)
        power += 1

    return result

#testt
print(is_balanced("({[]})"))
print(is_balanced("({[})"))

print(convert_to_binary(10))
print(convert_to_int("1010"))
