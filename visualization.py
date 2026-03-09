<<<<<<< HEAD
import matplotlib.pyplot as plt

def plot_vote_distribution(vote_count):
    projects = list(vote_count.keys())
    votes = list(vote_count.values())

    plt.figure()

    plt.bar(projects, votes)

    plt.xlabel("Projects")
    plt.ylabel("Votes")
    plt.title("Vote Distribution for Projects")

    plt.xticks(rotation=20)

    plt.show()

def plot_budget_allocation(projects, selected_projects):
    selected_cost = 0
    remaining_projects = []

    for name, data in projects.items():
        if name in selected_projects:
            selected_cost += data["cost"]
        else:
            remaining_projects.append(data["cost"])

    remaining_cost = sum(remaining_projects)

    labels = ["Selected Projects", "Unselected Projects"]
    sizes = [selected_cost, remaining_cost]

    plt.figure()

    plt.pie(sizes, labels=labels, autopct='%1.1f%%')

    plt.title("Budget Allocation")

=======
import matplotlib.pyplot as plt

def plot_vote_distribution(vote_count):
    projects = list(vote_count.keys())
    votes = list(vote_count.values())

    plt.figure()

    plt.bar(projects, votes)

    plt.xlabel("Projects")
    plt.ylabel("Votes")
    plt.title("Vote Distribution for Projects")

    plt.xticks(rotation=20)

    plt.show()

def plot_budget_allocation(projects, selected_projects):
    selected_cost = 0
    remaining_projects = []

    for name, data in projects.items():
        if name in selected_projects:
            selected_cost += data["cost"]
        else:
            remaining_projects.append(data["cost"])

    remaining_cost = sum(remaining_projects)

    labels = ["Selected Projects", "Unselected Projects"]
    sizes = [selected_cost, remaining_cost]

    plt.figure()

    plt.pie(sizes, labels=labels, autopct='%1.1f%%')

    plt.title("Budget Allocation")

>>>>>>> bbc6ca5c75cc95b0f8fceeb78066e9085fda8519
    plt.show()