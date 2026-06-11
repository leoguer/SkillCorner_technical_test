import pytest
from utils import process_line

"""
Rule 1: If the line number is a multiple of 5, return "Multiple of 5".
"""
def test_multiple_of_five():
    """Lines with index multiple of 5 return 'Multiple of 5' (priority 1)."""
    assert process_line(0, "anything") == "Multiple of 5"
    assert process_line(5, "test") == "Multiple of 5"
    assert process_line(10, "another test") == "Multiple of 5"
    assert process_line(15, "even with $") == "Multiple of 5"
    assert process_line(20, "ends with.") == "Multiple of 5"


"""
Rule 2: If the line contains a $, replace all spaces with _s.
"""
def test_dollar_sign_replaces_spaces():
    """Lines containing $ replace spaces with _s."""
    assert process_line(1, "hello world $") == "hello_world_$"
    assert process_line(2, "$ cash money") == "$_cash_money"
    assert process_line(3, "mid$le") == "mid$le"


def test_dollar_sign_does_not_apply_if_multiple_of_five():
    """Priority: multiple of 5 before $."""
    assert process_line(5, "has $ sign") == "Multiple of 5"


"""
Rule 3: If the line ends with a ., return the line as is.
"""
def test_line_ending_with_dot():
    """Lines ending with . are returned the same"""
    assert process_line(1, "ends with.") == "ends with."
    assert process_line(2, "Process 498758 succesfully run.") == "Process 498758 succesfully run."


def test_line_ending_with_dot_ignores_eol_chars():
    """Lines ending with . ignore \\r and \\n characters."""
    assert process_line(1, "ends with.\n") == "ends with.\n"
    assert process_line(1, "ends with.\r") == "ends with.\r"
    assert process_line(1, "ends with.\r\n") == "ends with.\r\n"


def test_line_ending_dot_does_not_apply_if_dollar():
    """Priority: $ before ending dot."""
    assert process_line(1, "ends with $") == "ends_with_$"


def test_line_ending_dot_does_not_apply_if_multiple_of_five():
    """Priority: multiple of 5 before ending period."""
    assert process_line(10, "ends with.") == "Multiple of 5"


"""
Rule 4: If the line is valid JSON, add an 'even' field (true if index is even, false otherwise).
"""
def test_valid_json_adds_even_field():
    """Valid JSON with 'even' field added based on index."""
    import json

    line = '{"player": {"first_name": "Sergio"}, "team": "Real Madrid"}'

    # Even index (2) → even: true
    result = process_line(2, line)
    data = json.loads(result)
    assert data["even"] is True

    # Odd index (1) → even: false
    result = process_line(1, line)
    data = json.loads(result)
    assert data["even"] is False


def test_valid_json_preserves_other_fields():
    """Valid JSON: other fields are preserved."""
    import json

    line = '{"player": {"first_name": "Kylian"}, "team": "PSG"}'
    result = process_line(1, line)
    data = json.loads(result)

    assert data["player"]["first_name"] == "Kylian"
    assert data["team"] == "PSG"


def test_json_with_dollar_sign_priority():
    """Priority: $ before JSON."""
    line = '{"amount": "$100"}'
    assert process_line(1, line) == '{"amount":_"$100"}'


def test_json_ending_with_period():
    """Priority: ending period before JSON (unless $ or multiple of 5)."""
    line = '{"player": {"first_name": "Harry"}, "team": "Tottenham"}.'
    assert process_line(1, line) == '{"player": {"first_name": "Harry"}, "team": "Tottenham"}.'


def test_invalid_json_falls_through():
    """Invalid JSON falls through to next case."""
    line = '{"invalid json'  # malformed JSON
    assert process_line(1, line) == "Nothing to display"


def test_json_with_quotes_wrapped():
    """Line with JSON wrapped in quotes → invalid JSON → Nothing to display."""
    line = '"{"player": {"first_name": "Edinson"}}."'
    assert process_line(1, line) == "Nothing to display"


def test_json_starting_not_with_brace():
    """Line not starting with { is not processed as JSON."""
    assert process_line(1, 'not starting with brace') == "Nothing to display"
    assert process_line(1, '  {"json": true}') == "Nothing to display"  # leading space

"""
Rule 5: If none of the previous conditions is satisfied, NEW_DATA equals "Nothing to display".
"""
def test_default_case():
    """Default case: Nothing to display."""
    assert process_line(1, "Match 756 has started") == "Nothing to display"
    assert process_line(3, "Process 5828 succesfully run") == "Nothing to display"
    assert process_line(7, "Error during match 90206") == "Nothing to display"
