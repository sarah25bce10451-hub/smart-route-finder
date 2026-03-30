# 🚀 Smart Route Finder using A* Algorithm

## 📌 Description

This project implements the **A* (A-Star) Search Algorithm** to find the shortest path between two nodes in a graph.

It simulates real-world navigation systems where the goal is to minimize cost (distance or time). The project also includes **graphical visualization**, making it easier to understand how the algorithm selects the optimal path.

---

## 🚀 Features

* 🔍 Finds shortest path between two nodes
* 🧠 Uses heuristic-based search (A*)
* 📊 Efficient compared to basic search algorithms
* 🖼️ Graph visualization using NetworkX and Matplotlib
* 🔴 Highlights the shortest path in the graph

---

## 🧠 Algorithm Used

**A* Search Algorithm**

Formula used:

```
f(n) = g(n) + h(n)
```

Where:

* `g(n)` = Actual cost from start node
* `h(n)` = Heuristic estimate to goal
* `f(n)` = Total estimated cost

---

## ▶️ How to Run

1. Clone the repository:

```
git clone https://github.com/sarah25bce10451-hub/smart-route-finder
```

2. Navigate to the project folder:

```
cd smart-route-finder
```

3. Install required libraries:

```
python3 -m pip install networkx matplotlib
```

4. Run the program:

```
python3 main.py
```

5. Enter start and goal nodes when prompted.

---

## 📊 Example

**Input:**

```
Start Node: A
Goal Node: G
```

**Output:**

```
Shortest Path: A → B → D → G
Total Cost: 4
```

---

## 🖼️ Visualization

The program generates a graphical representation of the graph:

* All nodes and edges are displayed
* Edge weights are labeled
* The shortest path is highlighted in **red**

👉 Output Example:

![output graph](image.png)

---

## 📁 Project Structure

```
smart-route-finder/
│── main.py                # A* Algorithm Implementation
│── shortest_path.png      # Output Visualization
│── README.md              # Project Documentation
```

---

## 📌 Applications

* 📍 GPS Navigation Systems
* 🤖 Robotics Path Planning
* 🎮 Game Development (AI movement)
* 🌐 Network Routing

---

## ⚠️ Challenges Faced

* Understanding heuristic functions
* Implementing priority queue using heapq
* Debugging path reconstruction
* Handling user inputs correctly

---

## 🔮 Future Improvements

* GUI-based interface
* Integration with real-world maps (Google Maps API)
* Dynamic traffic-based routing
* Handling larger and complex graphs

---

## 👩‍💻 Author

**Sarah Siddiqui**
Reg No: 25BCE10451

---

## 📚 References

* Python Documentation
* A* Algorithm Tutorials
* Course Materials (AI/ML)
