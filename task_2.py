from abc import ABC, abstractmethod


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
    def find_by_title(self, title: str) -> Book | None:
        raise NotImplementedError


class InMemoryLibrary(LibraryInterface):
    """In-memory library."""

    def __init__(self) -> None:
        self._books: list[Book] = []

    def add_book(self, title: str, author: str, year: str) -> None:
        if self.find_by_title(title):
            return
        self._books.append(Book(title, author, year))

    def remove_book(self, title: str) -> bool:
        book = self.find_by_title(title)
        if not book:
            return False
        self._books.remove(book)
        return True

    def list_books(self) -> list[Book]:
        return list(self._books)

    def find_by_title(self, title: str) -> Book | None:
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
        print(f"[LOG] add: {title}")
        self._inner.add_book(title, author, year)

    def remove_book(self, title: str) -> bool:
        print(f"[LOG] remove: {title}")
        return self._inner.remove_book(title)

    def list_books(self) -> list[Book]:
        print("[LOG] list")
        return self._inner.list_books()

    def find_by_title(self, title: str) -> Book | None:
        print(f"[LOG] find: {title}")
        return self._inner.find_by_title(title)


class LibraryManager:
    """CLI orchestrator."""

    def __init__(self, library: LibraryInterface) -> None:
        self.library = library

    def add_book(self, title: str, author: str, year: str) -> None:
        self.library.add_book(title, author, year)

    def remove_book(self, title: str) -> None:
        if not self.library.remove_book(title):
            print("Book not found")

    def show_books(self) -> None:
        books = self.library.list_books()
        if not books:
            print("No books")
            return
        for book in books:
            print(book)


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
                print("Invalid command. Please try again.")


if __name__ == "__main__":
    main()
