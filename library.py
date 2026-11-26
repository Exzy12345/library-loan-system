"""Library items that can be borrowed, renewed and returned (CS2513 Assignment 2)."""


class LoanError(Exception):
    """Raised when a loan operation is not allowed in the item's current state."""


def _validate_text(value, name):
    """Return value if it is a non-blank string, otherwise raise."""
    if not isinstance(value, str):
        raise TypeError(f"{name} must be a string")
    if not value.strip():
        raise ValueError(f"{name} must not be empty or all spaces")
    return value


def _validate_day(day):
    """Return day if it is an integer of 1 or more, otherwise raise."""
    if not isinstance(day, int) or isinstance(day, bool):
        raise TypeError("day must be an integer")
    if day < 1:
        raise ValueError("day must be 1 or more")
    return day


class LibraryItem:
    """Base class for anything the library can lend."""

    _LOAN_PERIOD = 0
    _FINE_PER_DAY = 0.0
    _MAX_FINE = 0.0

    def __init__(self, item_id, title):
        self._item_id = _validate_text(item_id, "item_id")
        self._title = _validate_text(title, "title")
        self._on_loan = False
        self._borrow_day = None
        self._due_date = None
        self._renewed = False

    @property
    def item_id(self):
        return self._item_id

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        self._title = _validate_text(value, "title")

    @property
    def is_on_loan(self):
        return self._on_loan

    @property
    def due_date(self):
        """The day the current loan is due, or None if not on loan."""
        return self._due_date

    def borrow(self, day):
        """Lend the item on the given day."""
        _validate_day(day)
        if self._on_loan:
            raise LoanError(f"{self._item_id} is already on loan")
        self._on_loan = True
        self._borrow_day = day
        self._due_date = day + self._LOAN_PERIOD
        self._renewed = False

    def return_item(self, day):
        """End the loan and return the fine as a float rounded to 2 places."""
        _validate_day(day)
        if not self._on_loan:
            raise LoanError(f"{self._item_id} is not on loan")
        if day < self._borrow_day:
            raise ValueError("cannot return an item before it was borrowed")

        days_on_loan = day - self._borrow_day
        days_late = max(0, days_on_loan - self._LOAN_PERIOD)
        fine = min(days_late * self._FINE_PER_DAY, self._MAX_FINE)

        self._on_loan = False
        self._borrow_day = None
        self._due_date = None
        self._renewed = False
        return float(round(fine, 2))

    def renew(self, day):
        """Extend the current loan by one loan period. Allowed once per loan."""
        _validate_day(day)
        if not self._on_loan:
            raise LoanError(f"{self._item_id} is not on loan")
        if self._renewed:
            raise LoanError(f"{self._item_id} has already been renewed")
        self._due_date += self._LOAN_PERIOD
        self._renewed = True

    def _loan_suffix(self):
        return " [on loan]" if self._on_loan else ""


class Book(LibraryItem):
    """A book: 14 day loan, 0.20 per day late, fine capped at 5.00."""

    _LOAN_PERIOD = 14
    _FINE_PER_DAY = 0.20
    _MAX_FINE = 5.00

    def __init__(self, item_id, title, author):
        super().__init__(item_id, title)
        self._author = _validate_text(author, "author")

    @property
    def author(self):
        return self._author

    def __str__(self):
        return f"{self._item_id}: {self._title} by {self._author}{self._loan_suffix()}"


class DVD(LibraryItem):
    """A DVD: 7 day loan, 1.00 per day late, fine capped at 10.00."""

    _LOAN_PERIOD = 7
    _FINE_PER_DAY = 1.00
    _MAX_FINE = 10.00

    def __init__(self, item_id, title, runtime):
        super().__init__(item_id, title)
        if not isinstance(runtime, int) or isinstance(runtime, bool):
            raise TypeError("runtime must be an integer")
        if not 1 <= runtime <= 600:
            raise ValueError("runtime must be between 1 and 600 minutes")
        self._runtime = runtime

    @property
    def runtime(self):
        return self._runtime

    def __str__(self):
        return f"{self._item_id}: {self._title} ({self._runtime} min){self._loan_suffix()}"