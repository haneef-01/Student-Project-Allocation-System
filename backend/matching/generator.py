import math
import random


def generate_instance(n_students, n_lecturers, projects_per_lecturer=6,
                      project_capacity=2, list_length=5, supervisor_slack=1.1,
                      seed=0):
    """Build a random SPA-P instance in the same shape as examples.py.

    Some projects are much more popular than others, as in real allocation
    rounds. The same seed always gives the same instance.
    """
    rng = random.Random(seed)

    project_lecturer = {}
    lecturer_prefs = {}
    count = 0
    for i in range(1, n_lecturers + 1):
        lecturer = f"l{i}"
        offered = []
        for _ in range(projects_per_lecturer):
            count += 1
            project = f"p{count}"
            project_lecturer[project] = lecturer
            offered.append(project)
        rng.shuffle(offered)  # the lecturer's own ranking of their projects
        lecturer_prefs[lecturer] = offered

    projects = list(project_lecturer)

    # Popularity: after shuffling, earlier projects get a bigger weight.
    popularity_order = projects[:]
    rng.shuffle(popularity_order)
    weight = {p: 1 / (i + 1) ** 0.5 for i, p in enumerate(popularity_order)}

    # Each student picks list_length projects, popular ones more often.
    student_prefs = {}
    for n in range(1, n_students + 1):
        keys = {p: rng.random() ** (1 / weight[p]) for p in projects}
        ranked = sorted(projects, key=lambda p: keys[p], reverse=True)
        student_prefs[f"s{n}"] = ranked[:list_length]

    # supervisor_slack 1.0 means each lecturer can take exactly their fair
    # share of students. Higher means more room, lower means less.
    lecturer_capacity = {
        l: math.ceil(supervisor_slack * n_students / n_lecturers)
        for l in lecturer_prefs
    }

    return {
        "student_prefs": student_prefs,
        "project_capacity": {p: project_capacity for p in projects},
        "project_lecturer": project_lecturer,
        "lecturer_capacity": lecturer_capacity,
        "lecturer_prefs": lecturer_prefs,
    }