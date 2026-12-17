
from errors import LibraryError, NotAvailableError, LimitReachedError
from loan import Loan


class Library:
    def __init__(self, name):
        self.name = name
        self.items = []

    def add(self, item):
        self.items.append(item)

    def find(self, title):
        for item in self.items:
            if item.title == title:
                return item
        return None

    def lend(self, title, member):
        item = self.find(title)

        if item is None:
            raise LibraryError(f"No book called {title}")

        if not member.can_borrow():
            raise LimitReachedError(
                f"{member.name} has reached the limit of {member.max_books}"
            )

        if not item.borrow():
            raise NotAvailableError(
                f"{title} is not available"
            )

        member.record(item)

        return Loan(title, member.name, item.loan_days())

    def __len__(self):
        return len(self.items)

    def __contains__(self, title):
        return self.find(title) is not None

    def __iter__(self):
        return iter(self.items)
