class Library:
    def __init__(self, policy, penalty_calculator):
        self.policy = policy
        self.penalty_calculator = penalty_calculator
        self.return_days = {}
        self.renewals = {}

    def borrow(self, reader, book, day):
        if book.status != "available":
            return False

        if len(reader.books) >= reader.limit:
            return False

        reader.books.append(book)
        book.status = "borrowed"
        self.return_days[book] = self.policy.get_return_day(day)
        self.renewals[book] = 0
        return True

    def renew(self, reader, book, day):
        if book not in reader.books:
            return False

        return_day = self.return_days[book]
        if not self.policy.can_renew(day, return_day, self.renewals[book]):
            return False

        self.return_days[book] = self.policy.extend(return_day)
        self.renewals[book] += 1
        return True

    def return_book(self, reader, book, day):
        if book not in reader.books:
            return None

        fine = self.penalty_calculator.calculate(self.return_days[book], day)
        reader.books.remove(book)
        book.status = "available"
        del self.return_days[book]
        del self.renewals[book]
        return fine