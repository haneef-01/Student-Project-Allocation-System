import random

def greedy_allocation(instance, order):
    """Each student in turn takes their best project that still has room.

    Ignores supervisor rankings. Used as a baseline, not a fair method.
    """
    project_capacity = instance["project_capacity"]
    project_lecturer = instance["project_lecturer"]
    lecturer_capacity = instance["lecturer_capacity"]

    assigned = {}
    project_load = {p: 0 for p in project_capacity}
    lecturer_load = {l: 0 for l in lecturer_capacity}

    for student in order:
        for project in instance["student_prefs"][student]:
            lecturer = project_lecturer[project]
            if (project_load[project] < project_capacity[project]
                    and lecturer_load[lecturer] < lecturer_capacity[lecturer]):
                assigned[student] = project
                project_load[project] += 1
                lecturer_load[lecturer] += 1
                break
    return assigned


def first_come_first_served(instance):
    """Students are served in the order they appear in the instance."""
    return greedy_allocation(instance, list(instance["student_prefs"]))


def random_allocation(instance, seed):
    """Students are served in a random order. The same seed gives the same result."""
    order = list(instance["student_prefs"])
    random.Random(seed).shuffle(order)
    return greedy_allocation(instance, order)