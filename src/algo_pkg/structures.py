class EmptyQueueError(Exception):
    """Исключение при обращении к пустой очереди."""
    pass

class Queue:
    """Очередь (FIFO) на базе списка."""

    def __init__(self) -> None:
        """Инициализирует пустую очередь."""
        self._items = []

    def enqueue(self, item) -> None:
        """Добавляет элемент в конец очереди."""
        self._items.append(item)

    def dequeue(self):
        """Удаляет и возвращает первый элемент очереди."""
        if self.isempty():
            raise EmptyQueueError("Очередь пуста")
        return self._items.pop(0)

    def isempty(self) -> bool:
        """Проверяет, пуста ли очередь."""
        return len(self._items) == 0

    def __len__(self) -> int:
        """Возвращает количество элементов в очереди."""
        return len(self._items)

    def __bool__(self) -> bool:
        """Возвращает True, если в очереди есть хотя бы один элемент."""
        return not self.isempty()

    def first(self):
        """Возвращает первый элемент очереди без его удаления."""
        if self.isempty():
            raise EmptyQueueError("Очередь пуста")
        return self._items[0]
    