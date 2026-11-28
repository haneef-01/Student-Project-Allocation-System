def blocking_pairs(instance, matching):
    """Return every (student, project) pair that blocks the matching.

    Follows the definition in Section 2 of Manlove and O'Malley (2008).
    """
    student_prefs = instance["student_prefs"]
    project_capacity = instance["project_capacity"]
    project_lecturer = instance["project_lecturer"]
    lecturer_capacity = instance["lecturer_capacity"]
    lecturer_prefs = instance["lecturer_prefs"]
    lecturer_rank = {
        l: {p: i for i, p in enumerate(projects)}
        for l, projects in lecturer_prefs.items()
    }

    def students_on(project):
        return [s for s, p in matching.items() if p == project]

    def students_with(lecturer):
        return [s for s, p in matching.items() if project_lecturer[p] == lecturer]

    blocking = []
    for student, prefs in student_prefs.items():
        for project in prefs:
            # Condition 2: the student must prefer this project to their current one
            if project == matching.get(student):
                continue
            if student in matching and prefs.index(project) > prefs.index(matching[student]):
                continue

            # Condition 3: the project must have a free place
            if len(students_on(project)) >= project_capacity[project]:
                continue

            lecturer = project_lecturer[project]
            if student in students_with(lecturer):
                # 3(a): same lecturer, and they prefer the new project
                if lecturer_rank[lecturer][project] < lecturer_rank[lecturer][matching[student]]:
                    blocking.append((student, project))
            elif len(students_with(lecturer)) < lecturer_capacity[lecturer]:
                # 3(b): the lecturer has a free place
                blocking.append((student, project))
            else:
                # 3(c): the lecturer is full but prefers this project to their worst one
                used = [p for p in lecturer_prefs[lecturer] if students_on(p)]
                worst = max(used, key=lambda p: lecturer_rank[lecturer][p])
                if lecturer_rank[lecturer][project] < lecturer_rank[lecturer][worst]:
                    blocking.append((student, project))
    return blocking
def has_coalition(instance, matching):
    """True if some students could swap projects and all do better."""
    student_prefs = instance["student_prefs"]

    # An arrow from a to b means a would prefer b's project to their own.
    arrows = {}
    for a in matching:
        prefs = student_prefs[a]
        arrows[a] = [
            b for b in matching
            if b != a
            and matching[b] in prefs
            and prefs.index(matching[b]) < prefs.index(matching[a])
        ]

    # A coalition is a loop of arrows. Search for one.
    state = {}  # student -> "visiting" or "done"

    def has_loop_from(student):
        state[student] = "visiting"
        for other in arrows[student]:
            if state.get(other) == "visiting":
                return True
            if other not in state and has_loop_from(other):
                return True
        state[student] = "done"
        return False

    return any(s not in state and has_loop_from(s) for s in matching)

def is_valid(instance, matching):
    """Check capacities and that every assigned project is acceptable."""
    for student, project in matching.items():
        if project not in instance["student_prefs"][student]:
            return False
    for project, capacity in instance["project_capacity"].items():
        if sum(1 for p in matching.values() if p == project) > capacity:
            return False
    for lecturer, capacity in instance["lecturer_capacity"].items():
        used = sum(
            1 for p in matching.values()
            if instance["project_lecturer"][p] == lecturer
        )
        if used > capacity:
            return False
    return True


def is_stable(instance, matching):
    """A matching is stable if it has no blocking pair and no coalition."""
    return not blocking_pairs(instance, matching) and not has_coalition(instance, matching)