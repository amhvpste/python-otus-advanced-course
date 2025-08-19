class CompressedList(list):
    def __iter__(self):
        return CompressedListIterator(self)


class CompressedListIterator:
    def __init__(self, arr):
        self.arr = arr        # список пар (елемент, кількість)
        self.index = 0        # індекс пари
        self.counter = 0      # скільки вже видали з поточної пари

    def __iter__(self):
        return self   # Ітератор повинен повертати сам себе

    def __next__(self):
        # Якщо всі пари пройдено — завершуємо ітерацію
        if self.index >= len(self.arr):
            raise StopIteration()

        value, count = self.arr[self.index]

        if self.counter < count:
            self.counter += 1
            return value
        else:
            # Перехід до наступної пари
            self.index += 1
            self.counter = 0
            return self.__next__()


# Приклад використання
original = [1, 1, 1, 1, 2, 2, 1, 1, 1, 3, 3, 3, 3]
compressed = CompressedList([(1, 4), (2, 2), (1, 3), (3, 4)])

decompressed = [x for x in compressed]

print("original:     ", original)
print("decompressed:", decompressed)
print("equal:       ", original == decompressed)
