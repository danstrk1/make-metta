# Day 1 -- import! and lib_string

`import!` loads a library into the current space. `lib_string` provides
string operations like `string-length`. The import returns `()` but
modifies the space so subsequent calls work.

## Your turn
Write the import and the query.
Then:  python3 tools/check.py adv_week01 --day 1
