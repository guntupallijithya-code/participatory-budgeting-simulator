<<<<<<< HEAD
import random

def generate_random_voters(project_names, num_voters=100):
    """
    Generate random voter preferences.

    Each voter randomly supports some projects.
    """

    voters = []

    for _ in range(num_voters):
        num_choices = random.randint(1, len(project_names))
        choices = random.sample(project_names, num_choices)
        voters.append(choices)

    return voters

def count_votes(voters):
    vote_count = {}

    for voter in voters:
        for project in voter:
            vote_count[project] = vote_count.get(project, 0) + 1

=======
import random

def generate_random_voters(project_names, num_voters=100):
    """
    Generate random voter preferences.

    Each voter randomly supports some projects.
    """

    voters = []

    for _ in range(num_voters):
        num_choices = random.randint(1, len(project_names))
        choices = random.sample(project_names, num_choices)
        voters.append(choices)

    return voters

def count_votes(voters):
    vote_count = {}

    for voter in voters:
        for project in voter:
            vote_count[project] = vote_count.get(project, 0) + 1

>>>>>>> bbc6ca5c75cc95b0f8fceeb78066e9085fda8519
    return vote_count