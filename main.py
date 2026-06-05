# main.py

from src.graph import Graph
from src.bfs_dfs import bfs, dfs
from src.dijkstra import dijkstra
from src.route_reconstruction import (
    reconstruct_path
)
from src.route_summary import (
    generate_route_summary
)
from src.visualization import (
    visualize_graph
)


city = Graph()

# Sample Road Network

city.add_edge("A", "B", 5)
city.add_edge("A", "C", 3)
city.add_edge("B", "D", 4)
city.add_edge("C", "D", 2)
city.add_edge("C", "E", 6)
city.add_edge("D", "F", 5)
city.add_edge("E", "F", 2)

while True:

    print("\n")
    print("=" * 50)
    print("INTELLIGENT ROUTE PLANNER")
    print("=" * 50)

    print("1. Display Graph")
    print("2. BFS Traversal")
    print("3. DFS Traversal")
    print("4. Find Shortest Route")
    print("5. Visualize Graph")
    print("6. Exit")

    choice = input(
        "\nEnter Choice: "
    )

    if choice == "1":

        city.display_graph()

    elif choice == "2":

        start = input(
            "Enter Start Node: "
        )

        bfs(city.graph, start)

    elif choice == "3":

        start = input(
            "Enter Start Node: "
        )

        dfs(city.graph, start)

    elif choice == "4":

        source = input(
            "Enter Source: "
        )

        destination = input(
            "Enter Destination: "
        )

        distances, parent = dijkstra(
            city.graph,
            source
        )

        path = reconstruct_path(
            parent,
            source,
            destination
        )

        if path:

            generate_route_summary(
                source,
                destination,
                path,
                distances[destination]
            )

        else:

            print(
                "No Path Found!"
            )

    elif choice == "5":

        visualize_graph(
            city.graph
        )

    elif choice == "6":

        print(
            "\nExiting Program..."
        )

        break

    else:

        print(
            "\nInvalid Choice!"
        )