# Case B-01: Pagination Duplicates

## Bug Report
Clients paging through `/items` report seeing the same item appear at the end of one page and the start of the next.

## Reproduction
Run `pytest track-b-backend-api/01-pagination-duplicates` to see the failing test cases.

## Acceptance Criteria
`get_page(items, page, page_size)` returns non-overlapping slices for 1-based `page` numbers (and raises `ValueError` if `page < 1` or `page_size < 1`), and `test_solution.py` stays untouched.