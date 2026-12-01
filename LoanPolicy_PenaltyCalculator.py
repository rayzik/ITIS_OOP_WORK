class LoanPolicy:
    def __init__(self, loan_days, renewal_days, max_renewals):
        self.loan_days = loan_days
        self.renewal_days = renewal_days
        self.max_renewals = max_renewals

    def get_return_day(self, day):
        return day + self.loan_days

    def can_renew(self, day, return_day, renewals):
        return day <= return_day and renewals < self.max_renewals

    def extend(self, return_day):
        return return_day + self.renewal_days


class PenaltyCalculator:
    def __init__(self, daily_rate):
        self.daily_rate = daily_rate

    def calculate(self, return_day, day):
        if day > return_day:
            return (day - return_day) * self.daily_rate

        return 0