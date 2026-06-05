# src/route_summary.py

def generate_route_summary(
        source,
        destination,
        path,
        distance):

    print("\n")
    print("=" * 40)

    print("ROUTE SUMMARY")

    print("=" * 40)

    print(f"Source      : {source}")
    print(f"Destination : {destination}")

    print(
        "Path        : "
        + " -> ".join(path)
    )

    print(f"Distance    : {distance} km")

    print("=" * 40)