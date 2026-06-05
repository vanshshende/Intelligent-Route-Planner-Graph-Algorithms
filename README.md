# Intelligent Route Planner Using Graph Algorithms

## Project Overview

The Intelligent Route Planner is a Data Structures and Algorithms project that finds the optimal route between two locations using graph algorithms.

The project models a road network as a weighted graph where locations are represented as nodes and roads are represented as weighted edges.

Using Dijkstra's Algorithm, the system computes the shortest route and displays route information such as path sequence and total distance.

---

## Problem Statement

Finding the best route between two locations is a common problem in navigation systems, delivery applications, logistics platforms, and transportation networks.

This project solves the shortest path problem using graph-based algorithms and efficient data structures.

---

## DSA Concepts Used

* Graphs
* Adjacency List
* BFS (Breadth First Search)
* DFS (Depth First Search)
* Dijkstra's Algorithm
* Priority Queue
* Min Heap
* Path Reconstruction

---

## Algorithm Explanation

### BFS

Used for graph traversal level by level.

### DFS

Used for graph traversal using depth-first exploration.

### Dijkstra's Algorithm

Used to find the shortest path between source and destination nodes.

Time Complexity:

O((V + E) log V)

Where:

* V = Number of Vertices
* E = Number of Edges

---

## Features

* Graph Creation using Adjacency List
* Add Nodes and Edges
* BFS Traversal
* DFS Traversal
* Dijkstra Shortest Path
* Route Reconstruction
* Route Summary Generation
* Graph Visualization using NetworkX
* Command Line Interface

---

## Project Structure

Intelligent-Route-Planner-Graph-Algorithms/

├── data/

├── src/

├── outputs/

├── images/

├── docs/

├── README.md

├── requirements.txt

└── main.py

---

## Installation

pip install -r requirements.txt

---

## Run Project

python main.py

---

## Sample Output

Source: A

Destination: F

Path:

A → C → D → F

Distance:

10 km

---

## Screenshots

### BFS Traversal

images/bfs_output.png

### DFS Traversal

images/dfs_output.png

### Shortest Path

images/shortest_path_output.png

### Graph Visualization

images/graph_visualization.png

---

## Learning Outcomes

Through this project, the following concepts were learned:

* Graph Data Structures
* Graph Traversal Algorithms
* Shortest Path Algorithms
* Priority Queue Implementation
* Route Optimization
* Algorithm Visualization
* GitHub Project Management

---

## Future Enhancements

* A* Algorithm
* Traffic Simulation
* Toll Cost Optimization
* CSV Data Loading
* Real-Time Route Updates

---

## Author

Vanshu Shende

DSA Project – Intelligent Route Planner Using Graph Algorithms
