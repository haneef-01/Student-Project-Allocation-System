from matching.evaluation import compare_methods
from matching.generator import generate_instance


def run_experiment(n_students, n_lecturers, runs=100, **settings):
    """Run every method on many random instances and average the measures."""
    totals = {}
    for seed in range(runs):
        instance = generate_instance(n_students, n_lecturers, seed=seed, **settings)
        for name, result in compare_methods(instance, seed).items():
            t = totals.setdefault(name, {
                "placed": 0, "first_choice": 0,
                "supervisor_rank": 0, "blocking_pairs": 0,
            })
            t["placed"] += result["placed"]
            t["first_choice"] += result["profile"].get(1, 0)
            t["supervisor_rank"] += result["supervisor_rank"]
            t["blocking_pairs"] += result["blocking_pairs"]
    return {
        name: {measure: value / runs for measure, value in t.items()}
        for name, t in totals.items()
    }