<<<<<<< HEAD
from data import projects, budget
from simulation import generate_random_voters, count_votes
from algorithms import greedy_selection
from visualization import plot_vote_distribution, plot_budget_allocation


def main():

    project_names = list(projects.keys())

    # simulate 100 voters
    voters = generate_random_voters(project_names, 100)

    vote_count = count_votes(voters)

    print("Vote Results:")
    for project, votes in vote_count.items():
        print(f"{project}: {votes}")

    selected, remaining = greedy_selection(projects, vote_count, budget)

    print("\nSelected Projects:")
    for project in selected:
        print(project)

    print("\nRemaining Budget:", remaining)

    # ---- Graphs ----
    plot_vote_distribution(vote_count)
    plot_budget_allocation(projects, selected)


if __name__ == "__main__":
=======
from data import projects, budget
from simulation import generate_random_voters, count_votes
from algorithms import greedy_selection
from visualization import plot_vote_distribution, plot_budget_allocation


def main():

    project_names = list(projects.keys())

    # simulate 100 voters
    voters = generate_random_voters(project_names, 100)

    vote_count = count_votes(voters)

    print("Vote Results:")
    for project, votes in vote_count.items():
        print(f"{project}: {votes}")

    selected, remaining = greedy_selection(projects, vote_count, budget)

    print("\nSelected Projects:")
    for project in selected:
        print(project)

    print("\nRemaining Budget:", remaining)

    # ---- Graphs ----
    plot_vote_distribution(vote_count)
    plot_budget_allocation(projects, selected)


if __name__ == "__main__":
>>>>>>> bbc6ca5c75cc95b0f8fceeb78066e9085fda8519
    main()