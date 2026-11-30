class Expense:
    """Model pengeluaran; atribut disimpan privat (encapsulation)."""
    def __init__(self, expense_id, title, category, amount, expense_date):
        self.__id = expense_id
        self.__title = title
        self.__category = category
        self.__amount = float(amount)
        self.__expense_date = expense_date

    @property
    def amount(self):
        return self.__amount

    @classmethod
    def from_row(cls, row):
        return cls(row["id"], row["title"], row["category"], row["amount"], row["expense_date"])

    def to_dict(self):
        return {
            "id": self.__id,
            "title": self.__title,
            "category": self.__category,
            "amount": self.__amount,
            "expense_date": self.__expense_date
        }
