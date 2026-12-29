"""Tail calls inside ``match`` statements (issue #4)."""

from tacopy import show_transformed_code, tacopy


@tacopy
def consume(items, accumulated=0):
    match items:
        case []:
            return accumulated
        case [_, *xs]:
            return consume(xs, accumulated + 1)


@tacopy
def classify(value, seen=0):
    match value:
        case int() if value > 10:
            return classify(value - 7, seen + 1)
        case int():
            return seen
        case [_, *rest]:
            return classify(rest, seen + 1)
        case _:
            return seen


@tacopy
def count_in_loop(rows, total=0):
    for row in rows:
        match row:
            case []:
                return total
            case _:
                total = total + len(row)
    return total


def test_match_subject_uses_updated_parameter():
    assert consume([1, 2, 3]) == 3
    assert consume([]) == 0
    assert consume(list(range(5000))) == 5000


def test_match_guard_and_patterns():
    assert classify(30) == 3
    assert classify([1, 2, 3]) == 3
    assert classify("x") == 0


def test_match_inside_for_loop():
    assert count_in_loop([[1], [2, 3], []]) == 3
    assert count_in_loop([[1], [2]]) == 2


def test_transformed_match_reads_temp_variable():
    code = show_transformed_code(consume)
    assert "match items:" not in code
    assert "match _tacopy_" in code
