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



# Add your own test classes and methods below.
# One behaviour per test, and a name that says what is being checked.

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