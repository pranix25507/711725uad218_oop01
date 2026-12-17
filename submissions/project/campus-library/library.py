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

    def report(self):
        lines = [f"- {item.describe()}, {item.loan_days()} days"
                 for item in self.items]
        return self.name + ":\n" + "\n".join(lines)