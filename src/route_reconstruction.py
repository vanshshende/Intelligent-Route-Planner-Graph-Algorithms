# src/route_reconstruction.py

def reconstruct_path(parent, source, destination):

    path = []

    current = destination

    while current != source:

        path.append(current)

        if current not in parent:
            return None

        current = parent[current]

    path.append(source)

    path.reverse()

    return path