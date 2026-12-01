import random

from matching.baselines import first_come_first_served, random_allocation
from matching.checker import blocking_pairs, has_coalition
from matching.spa_p import spa_p_approx


def choice_profile(instance, matching):
    """Count how many students got their 1st, 2nd, 3rd... choice, or nothing."""
    profile = {}
    for student, prefs in instance["student_prefs"].items():
        if student in matching:
            choice = prefs.index(matching[student]) + 1
        else:
            choice = "unallocated"
        profile[choice] = profile.get(choice, 0) + 1
    return profile

def average_supervisor_rank(instance, matching):
    """Average position (1 = best) of students' projects in their supervisor's list."""
    if not matching:
        return 0
    total = 0
    for project in matching.values():
        lecturer = instance["project_lecturer"][project]
        total += instance["lecturer_prefs"][lecturer].index(project) + 1
    return total / len(matching)


def compare_methods(instance, seed=0):
    """Run every method on the same instance and report the same measures."""
    order = list(instance["student_prefs"])
    random.Random(seed).shuffle(order)

    methods = {
        "spa-p-approx": spa_p_approx(instance, order),
        "first-come-first-served": first_come_first_served(instance),
        "random": random_allocation(instance, seed),
    }

    results = {}
    for name, matching in methods.items():
        results[name] = {
            "placed": len(matching),
            "profile": choice_profile(instance, matching),
            "supervisor_rank": average_supervisor_rank(instance, matching),
            "blocking_pairs": len(blocking_pairs(instance, matching)),
            "coalition": has_coalition(instance, matching),
        }
    return results