from abc import ABC, abstractmethod
from typing import Optional

from src.logging_config import get_logger

logger = get_logger("library_manager")


class Book:
    """Book entity."""

    def __init__(self, title: str, author: str, year: str) -> None:
        self.title = title.strip()
        self.author = author.strip()
        self.year = year.strip()

    def __str__(self) -> str:
        return f"Title: {self.title}, Author: {self.author}, Year: {self.year}"


class LibraryInterface(ABC):
    """Library contract."""

    @abstractmethod
    def add_book(self, title: str, author: str, year: str) -> None:
        raise NotImplementedError

    @abstractmethod
    def remove_book(self, title: str) -> bool:
        raise NotImplementedError

    @abstractmethod
    def list_books(self) -> list[Book]:
        raise NotImplementedError

    @abstractmethod
    def find_by_title(self, title: str) -> Optional[Book]:
        raise NotImplementedError


class InMemoryLibrary(LibraryInterface):
    """In-memory library."""

    def __init__(self) -> None:
        self._books: list[Book] = []

    def add_book(self, title: str, author: str, year: str) -> None:
        if self.find_by_title(title):
            logger.info("Book exists: %s", title)
            return
        self._books.append(Book(title, author, year))
        logger.info("Added: %s", title)

    def remove_book(self, title: str) -> bool:
        book = self.find_by_title(title)
        if not book:
            logger.info("Not found: %s", title)
            return False
        self._books.remove(book)
        logger.info("Removed: %s", title)
        return True

    def list_books(self) -> list[Book]:
        return list(self._books)

    def find_by_title(self, title: str) -> Optional[Book]:
        t = title.strip().lower()
        for b in self._books:
            if b.title.lower() == t:
                return b
        return None


class LoggingLibrary(LibraryInterface):
    """Logging decorator."""

    def __init__(self, inner: LibraryInterface) -> None:
        self._inner = inner

    def add_book(self, title: str, author: str, year: str) -> None:
        logger.info("Request add: %s", title)
        self._inner.add_book(title, author, year)

    def remove_book(self, title: str) -> bool:
        logger.info("Request remove: %s", title)
        return self._inner.remove_book(title)

    def list_books(self) -> list[Book]:
        logger.info("Request list")
        return self._inner.list_books()

    def find_by_title(self, title: str) -> Optional[Book]:
        logger.info("Request find: %s", title)
        return self._inner.find_by_title(title)


class LibraryManager:
    """CLI orchestrator."""

    def __init__(self, library: LibraryInterface) -> None:
        self.library = library

    def add_book(self, title: str, author: str, year: str) -> None:
        self.library.add_book(title, author, year)

    def remove_book(self, title: str) -> None:
        if not self.library.remove_book(title):
            logger.info("Book not found: %s", title)

    def show_books(self) -> None:
        books = self.library.list_books()
        if not books:
            logger.info("No books")
            return
        for book in books:
            logger.info("%s", book)


def main() -> None:
    """Entry point."""
    base = InMemoryLibrary()
    lib = LoggingLibrary(base)
    manager = LibraryManager(lib)

    while True:
        command = input("Enter command (add, remove, show, exit): ").strip().lower()
        match command:
            case "add":
                title = input("Enter book title: ").strip()
                author = input("Enter book author: ").strip()
                year = input("Enter book year: ").strip()
                manager.add_book(title, author, year)
            case "remove":
                title = input("Enter book title to remove: ").strip()
                manager.remove_book(title)
            case "show":
                manager.show_books()
            case "exit":
                break
            case _:
                logger.info("Invalid command: %s", command)


if __name__ == "__main__":
    main()
