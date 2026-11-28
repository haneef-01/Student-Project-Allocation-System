from itertools import permutations

from matching.checker import blocking_pairs, has_coalition, is_stable, is_valid
from matching.examples import FIGURE_1, SWAP, THREE_STUDENTS
from matching.spa_p import spa_p_approx


def test_figure_1_s1_first_gives_m1():
    assert spa_p_approx(FIGURE_1, ["s1", "s2"]) == {"s1": "p1"}


def test_figure_1_s2_first_gives_m2():
    assert spa_p_approx(FIGURE_1, ["s2", "s1"]) == {"s1": "p2", "s2": "p1"}


def test_three_students_order_changes_who_gets_a_place():
    assert spa_p_approx(THREE_STUDENTS, ["s1", "s2", "s3"]) == {"s1": "p1", "s2": "p3"}
    assert spa_p_approx(THREE_STUDENTS, ["s3", "s1", "s2"]) == {"s3": "p1", "s1": "p3"}


def test_empty_matching_has_blocking_pairs():
    assert blocking_pairs(FIGURE_1, {}) == [("s1", "p1"), ("s1", "p2"), ("s2", "p1")]


def test_coalition_is_found_even_without_a_blocking_pair():
    unswapped = {"s1": "p1", "s2": "p2"}
    assert blocking_pairs(SWAP, unswapped) == []
    assert has_coalition(SWAP, unswapped)
    assert not is_stable(SWAP, unswapped)


def test_every_application_order_gives_a_valid_stable_matching():
    for instance in (FIGURE_1, SWAP, THREE_STUDENTS):
        for order in permutations(instance["student_prefs"]):
            result = spa_p_approx(instance, list(order))
            assert is_valid(instance, result)
            assert is_stable(instance, result)