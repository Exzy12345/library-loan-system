# Prompt log

Student name: Exauce Mongali

Student number:125348816

## Tools

AI tool and model used: ChatGpt, GPT 5 (part 1) for understanding. Claude, Sonnet 5.5(part 2) for coding.

AI help with drafting tests in Part 1 (which tests, and what you changed), or "None":

R5: ChatGPT and the lecture notes helped identify boundary values, such as day 0, day 1 and day 2.

R6: I initially used day 1 instead of a suitable borrowing day that would allow me to test an earlier return date. I corrected this to day 10 so I could properly test on the borrowing day, within the loan period, and after the loan period.

ChatGPT helped me work out the expected fine for returning the book on day 27, taking the 14 day-loan period and €0.20 daily late fee into account.
-calculate days on loan: 27-19 = 17 days
-subtract the 14-day loan period: 17-14 = 3 late days
-Multiply by the daily late fee: 3*0.20 = 0.60

R7:
ChatGPT helped distinguish between the borrowing date and the return date when calculating the loan period.

R11:ChatGPT helped calculate the number of late days required to reach the maximum DVD fine for test_dvd_fine_at_cap.

R13: I initially did not consider extending the due date when renewing an item. ChatGPT helped me identify this  and suggested the assumption that renewing an item extends its due date by one additional loan period. I added a test to check that the due date is extended by 14 days for a Book.






## Step 1: Baseline

Tests passing with the baseline prompt: 0 of 65
Observations: test_library.py failed at its first line;'from library import LoanError, LibraryItem, Book, DVD, with ImportError: cannot import name 'LoanError'. No tests ran, so 0 passed.

## Step 2: Iterations

Copy this block for each iteration.

### Iteration 1

```
(paste the prompt here)
```
Write a single Python module called library.py. Do not modify, add or remove tests.

Requirements:
ID Requirement
R1 LoanError is an exception class that inherits from Exception.
R2 LibraryItem(item_id, title) creates an item. Both arguments must be strings: any other
type raises TypeError, and an empty or all-space string raises ValueError.
R3 item_id is a read-only property. title is a property whose setter applies the same
validation as the constructor.
R4 is_on_loan is a read-only property that is False when an item is created.
R5 borrow(day) lends the item. day must be an integer (TypeError otherwise) of 1 or more
(ValueError otherwise). Borrowing an item already on loan raises LoanError.
R6 return_item(day) ends the loan and returns the fine as a float rounded to 2 decimal
places. Returning an item not on loan raises LoanError. day follows the R5 rules, and a
day earlier than the borrowing day raises ValueError.
R7 Days on loan = return day minus borrowing day. No fine is due if the days on loan do
not exceed the item's loan period.
R8 Book(item_id, title, author) inherits from LibraryItem. author follows the R2 rules for
strings.
R9 A Book's loan period is 14 days. Each day late costs 0.20, and the fine is capped at
5.00.
R10 DVD(item_id, title, runtime) inherits from LibraryItem. runtime is in minutes: it must
be an integer (TypeError otherwise) from 1 to 600 inclusive (ValueError otherwise).
R11 A DVD's loan period is 7 days. Each day late costs 1.00, and the fine is capped at
10.00.
R12 str() of a Book gives "B-17: Dubliners by James Joyce" and of a DVD gives "D-04:
Brooklyn (112 min)". If the item is on loan, " [on loan]" is added to the end.
R13 A borrower may renew an item that is on loan

Conventions:
- Follow PEP 8
- Instance variables are protected 
- Validate in __init__ and in setters
- No external libraries
Make sure all tests pass.

Tests passed: 59 of 65 (4 failures, 2 errors)

- What you will change in the next prompt, and why:
I will tell the AI to run the tests itself and state what "done" means because I had to run the tests manually.

 Why: the AI said it could not run my test file, so it could only check its code by reasoning about it.

- I will add state the renewal rules for (R13) and say what renew(day) does with its day argument.
Why: the AI said "the requirment doesn't say, so it only validated the day and did not use it.

- I will give examples for the fine boundaries.
Why: examples will remove guesses about when a loan counts as late.

## Changes to my tests after Part 1

List each change and the reason, or write "None".

- test_new_book_is_not_on_loan (R4): changed assertTrue to assertFalse.
   Reason: R4 says is_on_loan is False when an item is created.

- test_title_can_be_changed (R3): changed the expected title from "Ulyses" to "Ulysses". Reason: the setter stores the value it is given, "Ulysses" must give "Ulysses" not "Ulyses".

-  test_author_empty_string (R8): changed the expected exception from TypeError to ValueError. 
Reason: R8 applies the R2 rules, where an empty string raises ValueError and only a non-string raises TypeError.

- test_runtime_above_boundary (R10): changed the expected exception from TypeError to ValueError. Reason: R10 says an out-of-range runtime (601) raises ValueError.

- test_book_loan_period (R9): changed the expected fine for a return on day 15 from 0.20 to 0.0. 
Reason: borrowed on day 1, that is 14 days on loan, which does not exceed the 14 day period, so no fine is due.

- test_dvd_loan_period (R11): changed the expected fine for a return on day 8 from 1.00 to 0.0. 
Reason: borrowed on day 1, that is 7 days on loan, which does
   not exceed the 7 day period, so no fine is due.

### Iteration 2

```
(paste the prompt)
```
I corrected six tests in test_library.py. 
The changes:
- test_new_book_is_not_on_loan: assertFalse (R4)
- test_title_can_be_changed: expects "Ulysses" (R3)
- test_author_empty_string: expects ValueError (R8)
- test_runtime_above_boundary: expects ValueError (R10)
- test_book_loan_period: day 15 gives a fine of 0.0 (R9)
- test_dvd_loan_period: day 8 gives a fine of 0.0 (R11)

DONE MEANS: every test in test_library.py passes when run with `python -m unittest -v test_library`. Run the tests yourself and tell me how many passed and failed.

DO NOT EDIT THE TEST FILES. Change library.py only. If a test looks wrong,
tell me which one and quote the requirement it breaks, and leave it failing.

RENEWAL RULES (R13). These are my decisions, so do not go beyond them:
- An item can be renewed only while it is on loan. Otherwise raise LoanError.
- It can be renewed once per loan. A second renewal raises LoanError.
- renew(day) checks day by the R5 rules: TypeError if not an integer,
  ValueError if less than 1. It does not use the day for anything else.
- A renewal adds one loan period to the due date: 14 days for a Book,
  7 days for a DVD.
- due_date is a read-only property, None when the item is not on loan.

EXAMPLES (borrowed on day 1):
- Book returned on day 15 (14 days on loan): fine 0.00
- Book returned on day 16 (1 day late): fine 0.20
- Book returned on day 40 (25 days late): fine 5.00
- Book returned on day 41 (26 days late): fine 5.00, capped
- DVD returned on day 8 (7 days on loan): fine 0.00
- DVD returned on day 9 (1 day late): fine 1.00
- DVD returned on day 18 (10 days late): fine 10.00
- DVD returned on day 19 (11 days late): fine 10.00, capped
- A Book borrowed on day 1 and renewed on day 2 has due_date 29 

Follow PEP 8, keep attributes protected, and use only the standard library.

TESTS (test_library.py):
"""Unit tests for library.py (CS2513 Assignment 2).

Part 1: write your tests here, working only from the requirements document.
There is no library.py yet, so running this file will fail with an import
error until Part 2. That is expected.

Run with:  python -m unittest -v test_library
"""
import unittest

from library import LoanError, LibraryItem, Book, DVD


class TestBook(unittest.TestCase):

    def setUp(self):
        # A valid Book, created fresh before every test in this class.
        self.book = Book("B-17", "Dubliners", "James Joyce")

    # Worked example. Covers R4: is_on_loan is False when an item is created.
    def test_new_book_is_not_on_loan(self):
        self.assertFalse(self.book.is_on_loan)


    #R1
class TestLoanError(unittest.TestCase):
    def test_loan_error_inherits_from_exception(self):
        self.assertTrue(issubclass(LoanError,Exception))

#R2
class TestLibraryItem(unittest.TestCase):
    def test_item_with_strings(self):
        item = LibraryItem("B-17","Dubliners")
        self.assertEqual(item.item_id, "B-17")
        self.assertEqual(item.title, "Dubliners")


    def test_itemid_without_strings(self):
        with self.assertRaises(TypeError):
            LibraryItem(17, "Dubliners")

    def test_title_without_strings(self):
        with self.assertRaises(TypeError):
            LibraryItem("B-17",67)


    def test_itemid_empty_space(self):
        with self.assertRaises(ValueError):
            LibraryItem(" ","Dubliners")

    def test_title_empty_space(self):
        with self.assertRaises(ValueError):
            LibraryItem("B-17","  ")

    def test_itemid_empty_string(self):
       with self.assertRaises(ValueError):
        LibraryItem("", "Dubliners")

    def test_title_empty_string(self):
       with self.assertRaises(ValueError):
          LibraryItem("B-17", "")

#R3
class TestTitleAndItemID(unittest.TestCase):
    def setUp(self):
        self.item = LibraryItem("B-17","Dubliners")

    def test_item_id_read_only(self):
        with self.assertRaises(AttributeError):
            self.item.item_id = "A-67"

    def test_title_can_be_changed(self):
        self.item.title = "Ulysses"
        self.assertEqual(self.item.title, "Ulysses")

    def test_title_invalid_type(self):
        with self.assertRaises(TypeError):
            self.item.title = 123

    def test_title_empty_string(self):
        with self.assertRaises(ValueError):
            self.item.title = ""

    def test_title_all_space(self):
        with self.assertRaises(ValueError):
            self.item.title = "  "

#R5 
class TestBorrow(unittest.TestCase):
    def setUp(self):
        self.book = Book("B-17", "Dubliners", "James Joyce")


    def test_borrow_book_on_loan(self):
        self.book.borrow(1)
        self.assertTrue(self.book.is_on_loan)

#One value per partition, plus each boundary

    def test_borrow_negative_day(self):
        with self.assertRaises(ValueError):
            self.book.borrow(-1)

    def test_borrow_below_boundary_day(self):
        with self.assertRaises(ValueError):
            self.book.borrow(0)


    def test_borrow_at_boundary_day(self):
        self.book.borrow(1)
        self.assertTrue(self.book.is_on_loan)


    def test_borrow_above_boundary_day(self):
        self.book.borrow(2)
        self.assertTrue(self.book.is_on_loan)

    def test_borrow_non_integer_day(self):
        with self.assertRaises(TypeError):
            self.book.borrow("1")

    def test_borrow_book_already_on_loan(self):
        self.book.borrow(1)
        with self.assertRaises(LoanError):
            self.book.borrow(2)

#R6
class TestReturn(unittest.TestCase):
    def setUp(self):
        self.book = Book("B-17", "Dubliners", "James Joyce")
        self.book.borrow(10) #book borrowed on day 10
   #Invalid
    def test_return_non_int_day_type_error(self):
        for bad in ("12", 2.5, None):
            with self.subTest(day=bad):
                with self.assertRaises(TypeError):
                    self.book.return_item(bad)

    def test_return_day_0(self):
        with self.assertRaises(ValueError):
            self.book.return_item(0)

    def test_return_day_neg(self):
        with self.assertRaises(ValueError):
            self.book.return_item(-1)

    def test_return_before_day_borrowing(self):
        with self.assertRaises(ValueError):
            self.book.return_item(9)

    #success
    def test_return_on_time(self):
        self.assertEqual(self.book.return_item(12),0.0)

    def test_return_late(self):
        fine = self.book.return_item(27)
        self.assertEqual(fine,0.60)
        self.assertIsInstance(fine, float)

    def test_return_fine_round_2_dec_place(self):
        fine = self.book.return_item(27)
        self.assertEqual(fine,round(fine, 2))

    #Loans

    def test_return_book_not_on_loan(self):
        book = Book("B-18", "Ulysses", "James Joyce")
        with self.assertRaises(LoanError):
            book.return_item(5)

    def test_return_book_already_returned(self):
        self.book.return_item(12)
        with self.assertRaises(LoanError):
            self.book.return_item(13)

    def test_return_ends_the_loan(self):
        self.book.return_item(12)
        self.assertFalse(self.book.is_on_loan)

#R7
class TestDaysOnLoan(unittest.TestCase):
        def setUp(self):
            self.book = Book("B-17","Dubliners","James Joyce")

        def test_days_on_loan_is_return_day_minus_borrow_day(self):
            self.book.borrow(10)
        #25-10 = 15 days on loan, which is 1 day over the 14 day period
            self.assertEqual(self.book.return_item(25), 0.20)

        def test_loan_period_no_fine(self):
            self.book.borrow(10)
            self.assertEqual(self.book.return_item(24),0.0) #24-10 = 14 

#R8
class TestBookStringRule(unittest.TestCase):
    def test_book_inherits_from_library_item(self):
        book = Book("B-17", "Dubliners", "James Joyce")
        self.assertIsInstance(book, LibraryItem)

    def test_author_non_string(self):
        with self.assertRaises(TypeError):
            Book("B-17", "Dubliners", 123)

    def test_author_empty_string(self):
        with self.assertRaises(ValueError):
            Book("B-17", "Dubliners", "")

    def test_author_empty_space(self):
        with self.assertRaises(ValueError):
            Book("B-17", "Dubliners", "  ")

#R9
class TestBookLoanRules(unittest.TestCase):
    def setUp(self):
        self.book = Book("B-17","Dubliners","James Joyce")

    #Book loan period = 14 days
    #Each late day = €.20
    #max fine =€5
    def test_book_loan_period(self):
        self.book.borrow(1)
        self.assertEqual(self.book.return_item(15),0.0)#14 days on loan, no fine.

    def test_book_fine_per_day(self):
        self.book.borrow(1)
        self.assertEqual(self.book.return_item(16),0.20)#15 days on loan, 1 day late = €0.20 fine

    def test_book_max_fine(self):
        self.book.borrow(1)
        self.assertEqual(self.book.return_item(100),5.00)#100 days = €5 fine

#boundaries
    def test_book_fine_three_days_late(self):
        self.book.borrow(1)
        self.assertEqual(self.book.return_item(18), 0.60)#17 days on loan


    def test_book_fine_just_below_cap(self):
        self.book.borrow(1)
        self.assertEqual(self.book.return_item(39), 4.80)# 38 days, 24 late

    def test_book_fine_at_cap(self):
        self.book.borrow(1)
        self.assertEqual(self.book.return_item(40), 5.00)# 39 days, 25 late

    def test_book_fine_one_day_past_cap_is_capped(self):
        self.book.borrow(1)
        self.assertEqual(self.book.return_item(41), 5.00)#40 days, 26 late

#R10
class TestDVD(unittest.TestCase):
    def test_dvd_inherits_library_item(self):
        dvd = DVD("D-04", "Brooklyn", 112)
        self.assertIsInstance(dvd, LibraryItem)

    #Invalid

    def test_runtime_non_integer(self):
        with self.assertRaises(TypeError):
            DVD("D-04", "Brooklyn", "112")

    def test_runtime_below_boundary(self):
        with self.assertRaises(ValueError):
            DVD("D-04", "Brooklyn", 0)

    def test_runtime_above_boundary(self):
        with self.assertRaises(ValueError):
            DVD("D-04", "Brooklyn", 601)

            #success
    def test_runtime_at_minimum(self):
        DVD("D-04", "Brooklyn", 1)

    def test_runtime_at_maximum(self):
        DVD("D-04", "Brooklyn", 600)




#R11
class TestDVDLoanRules(unittest.TestCase):
    def setUp(self):
        self.dvd = DVD("D-04", "Brooklyn", 112)

    def test_dvd_loan_period(self):
        self.dvd.borrow(1)
        self.assertEqual(self.dvd.return_item(8), 0.0)

    def test_dvd_fine_per_day(self):
        self.dvd.borrow(1)
        self.assertEqual(self.dvd.return_item(9), 1.00)

    def test_dvd_maximum_fine(self):
        self.dvd.borrow(1)
        self.assertEqual(self.dvd.return_item(100), 10.00)
     #Boundaries
    def test_dvd_fine_just_below_cap(self):
        self.dvd.borrow(1)
        self.assertEqual(self.dvd.return_item(17), 9.00)#16 days, 9 late

    def test_dvd_fine_at_cap(self):
        self.dvd.borrow(1)
        self.assertEqual(self.dvd.return_item(18), 10.00)#17 days, 10 late

    def test_dvd_fine_one_day_past_cap_is_capped(self):
        self.dvd.borrow(1)
        self.assertEqual(self.dvd.return_item(19), 10.00)#18 days, 11 late

#R12
class TestStringRepresentation(unittest.TestCase):
    def test_book_string(self):
        book = Book("B-17", "Dubliners", "James Joyce")
        self.assertEqual(str(book),"B-17: Dubliners by James Joyce")

    def test_book_string_on_loan(self):
        book = Book("B-17", "Dubliners", "James Joyce")
        book.borrow(1)
        self.assertEqual(str(book),
            "B-17: Dubliners by James Joyce [on loan]")

    def test_dvd_string(self):
        dvd = DVD("D-04", "Brooklyn", 112)
        self.assertEqual(str(dvd),"D-04: Brooklyn (112 min)")

    def test_dvd_string_on_loan(self):
        dvd = DVD("D-04", "Brooklyn", 112)
        dvd.borrow(1)
        self.assertEqual(str(dvd),"D-04: Brooklyn (112 min) [on loan]" )

#R13
class TestRenewal(unittest.TestCase):
    def setUp(self):
        self.book = Book("B-17", "Dubliners", "James Joyce")
        self.book.borrow(1)  #Borrow book

#book is borrowed on day 1, so it is already on loan. (2) is a valid renewal day.
    def test_renew_book_on_loan(self):
        #renew book and check due date
        original_due_date = self.book.due_date
        self.book.renew(2)
        self.assertEqual(self.book.due_date, original_due_date + 14)# check that the due that has been extended by 14 days

    def test_renew_book_not_on_loan(self):
        #cannot renew a book that is not borrowed
        book = Book("B-18", "48 Laws of Power", "Robert Greene")
        with self.assertRaises(LoanError):
            book.renew(2)

    def test_renew_non_integer_day(self):
        for bad in ("2", 2.5, None):
            with self.subTest(day=bad):
                with self.assertRaises(TypeError):
                    self.book.renew(bad)   
    def test_renew_invalid_day(self):
        for bad in (0, -1):
            with self.subTest(day=bad):
                with self.assertRaises(ValueError):
                    self.book.renew(bad)
                        
    def test_renew_item_once_only(self):
        self.book.renew(2)
        with self.assertRaises(LoanError):
            self.book.renew(3)     

if __name__ == "__main__":
    unittest.main()

Tests passed: 65 of 65

- What you will change in the next prompt, and why:
Nothing. All 65 tests passed, so no further prompt was needed.

## Changes to my tests after Part 2

List each change and the reason, or write "None".

None

## Continuous integration (optional)

Repository link or screenshot of a passing run:
No

## Declaration

I wrote and reviewed the tests in test_library.py before generating any implementation. AI assistance with the tests, if any, is listed in this log. Every prompt I used in Part 2 is recorded here in full. Any change to my tests after Part 1 is listed with its reason.

Signed: Exauce Mongali

Date: 23/11/2026
