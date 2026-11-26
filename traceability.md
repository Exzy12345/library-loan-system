# Traceability table

Student name:Exauce Mongali

Student number:125348816

List the names of every test that checks each requirement. Every requirement must have at least one test.


| Requirement | Tests |
| --- | --- |
| R1 | test_loan_error_inherits_from_exception |
| R2 | test_item_with_strings, test_itemid_without_strings, test_title_without_strings, test_itemid_empty_space, test_title_empty_space, test_itemid_empty_string, test_title_empty_string |
| R3 | test_item_id_read_only, test_title_can_be_changed, test_title_invalid_type, test_title_empty_string, test_title_all_space |
| R4 | test_new_book_is_not_on_loan, test_borrow_book_on_loan, test_return_ends_the_loan |
| R5 | test_borrow_book_on_loan, test_borrow_negative_day, test_borrow_below_boundary_day, test_borrow_at_boundary_day, test_borrow_above_boundary_day, test_borrow_non_integer_day, test_borrow_book_already_on_loan |
| R6 | test_return_non_int_day_type_error, test_return_day_0, test_return_day_neg, test_return_before_day_borrowing, test_return_on_time, test_return_late, test_return_fine_round_2_dec_place, test_return_book_not_on_loan, test_return_book_already_returned, test_return_ends_the_loan |
| R7 | test_days_on_loan_is_return_day_minus_borrow_day, test_loan_period_no_fine, test_book_loan_period, test_book_fine_per_day |
| R8 | test_book_inherits_from_library_item, test_author_non_string, test_author_empty_string, test_author_empty_space |
| R9 | test_book_loan_period, test_book_fine_per_day, test_book_max_fine, test_book_fine_three_days_late, test_book_fine_just_below_cap, test_book_fine_at_cap, test_book_fine_one_day_past_cap_is_capped |
| R10 | test_dvd_inherits_library_item, test_runtime_non_integer, test_runtime_below_boundary, test_runtime_above_boundary, test_runtime_at_minimum, test_runtime_at_maximum |
| R11 | test_dvd_loan_period, test_dvd_fine_per_day, test_dvd_maximum_fine, test_dvd_fine_just_below_cap, test_dvd_fine_at_cap, test_dvd_fine_one_day_past_cap_is_capped |
| R12 | test_book_string, test_book_string_on_loan, test_dvd_string, test_dvd_string_on_loan |
| R13 | test_renew_book_on_loan, test_renew_book_not_on_loan, test_renew_non_integer_day, test_renew_invalid_day, test_renew_item_once_only |

## Assumptions for R13 (renewal)

State each decision you made about renewal, and the tests that check it.

| Assumption | Tests |
| --- | --- |
| A book must be on loan before it can be renewed | test_renew_book_on_loan, test_renew_book_not_on_loan |
| Renewing a book extends its due date by 14 days | test_renew_book_on_loan |
| The renewal day must be an integer | test_renew_non_integer_day |
| The renewal day must be at least 1 | test_renew_invalid_day |
| A book can only be renewed once | test_renew_item_once_only |
| The renewal method is renew(day), and an item on loan has a due_date (the borrow day plus the loan period, so day 15 for a Book borrowed on day 1) | test_renew_book_on_loan |