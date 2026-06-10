Write a Python program that takes the file `data.log` as an argument and, for each line of this input file, prints a line to the screen in the format: `"LINE_NUMBER : NEW_DATA"`.

Computing `LINE_NUMBER`: the line number in the input file. The first line is line 0.

Computing `NEW_DATA`, based on the following cases:

- If `LINE_NUMBER` is a multiple of 5, `NEW_DATA` equals `"Multiple of 5"` (remember that 0 is a multiple of every integer).
- If the input line contains at least one `$` character, replace every space character with `_` and assign the result to `NEW_DATA`.
- If the line ends with the character `.` (ignoring the end-of-line characters `\r` and `\n`), `NEW_DATA` = the input line.
- If the first character of the input line is `{`, deserialize the line (which is in JSON format), add the key `"even"` to the dictionary with the value `True` if `LINE_NUMBER` is even (`False` otherwise). Then serialize this new dictionary back to JSON and assign the result to `NEW_DATA`.
- If none of the previous conditions is satisfied, `NEW_DATA` equals `"Nothing to display"`.

If several rules are true for the computation of `NEW_DATA`, only the rule highest in the list applies.
