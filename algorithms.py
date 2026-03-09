<<<<<<< HEAD
def greedy_selection(projects, vote_count, budget):

    # add vote information to projects
    for project in projects:
        projects[project]["votes"] = vote_count.get(project, 0)

    # sort projects by votes (descending)
    sorted_projects = sorted(
        projects.items(),
        key=lambda x: x[1]["votes"],
        reverse=True
    )

    selected_projects = []
    remaining_budget = budget

    for name, data in sorted_projects:
        if data["cost"] <= remaining_budget:
            selected_projects.append(name)
            remaining_budget -= data["cost"]

=======
def greedy_selection(projects, vote_count, budget):

    # add vote information to projects
    for project in projects:
        projects[project]["votes"] = vote_count.get(project, 0)

    # sort projects by votes (descending)
    sorted_projects = sorted(
        projects.items(),
        key=lambda x: x[1]["votes"],
        reverse=True
    )

    selected_projects = []
    remaining_budget = budget

    for name, data in sorted_projects:
        if data["cost"] <= remaining_budget:
            selected_projects.append(name)
            remaining_budget -= data["cost"]

>>>>>>> bbc6ca5c75cc95b0f8fceeb78066e9085fda8519
    return selected_projects, remaining_budget