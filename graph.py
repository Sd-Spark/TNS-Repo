# FRIENDS = {
#     "Aisha": ["Ben", "Carla"],
#     "Ben":   ["Aisha", "Dev"],
#     "Carla": ["Aisha", "Dev"],
#     "Dev":   ["Ben", "Carla", "Eli"],
#     "Eli":   ["Dev"],
# }


# def add_person(graph, name):
#     """Put `name` in the graph with no friends yet - unless already there."""
#     # TODO: if name is not already a key in graph, give it an empty list.
#     if name not in graph:
#         graph[name] = []


# def add_friendship(graph, a, b):
#     """Link a and b BOTH ways. Friendship is mutual."""
#     # TODO: make sure BOTH names exist, then append each to the other's
#     #       list - but only if they are not already in there.
#     add_person(graph, a)
#     add_person(graph, b)

FRIENDS = {
    "Aisha": ["Ben", "Carla"],
    "Ben":   ["Aisha", "Dev"],
    "Carla": ["Aisha", "Dev"],
    "Dev":   ["Ben", "Carla", "Eli"],
    "Eli":   ["Dev"],
}

def add_person(graph, name):
    if name not in graph:
        graph[name] = []

def add_friendship(graph, a, b):
    add_person(graph, a)
    add_person(graph, b)

    if b not in g[a]:
        g[a].append(b)

    if a not in g[b]:
        g[b].append(a)



tgt = input("Enter the name of the person :")

def count_person(graph, target):
    for person in graph:                        
        if person == target:                   #count no. of friends one person has....
            return len(graph[person])

res = count_person(FRIENDS, tgt)
print(res)