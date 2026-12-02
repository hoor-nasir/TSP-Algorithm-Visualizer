# TSP Algorithm Visualizer & Performance Analyzer

An interactive algorithm visualization and performance analysis platform developed for the Design and Analysis of Algorithms (DAA) course.

## Project Overview

This project explores the Travelling Salesman Problem (TSP), a classical optimization problem that aims to find the shortest possible route visiting every city exactly once and returning to the starting city.

The application implements and compares four algorithmic approaches using identical city configurations to evaluate computational efficiency, solution quality, and scalability.

## Key Features

- Interactive random city generation
- Configurable city count from 4 to 15
- Four TSP solving algorithms
- Animated route visualization
- Euclidean distance matrix
- Mathematical route distance verification
- Side-by-side algorithm comparison
- Execution time and search effort analysis
- Optimality gap and speedup calculation
- Theoretical time complexity comparison
- Experimental scalability testing with multiple trials
- CSV export
- Customized Ivory and Burgundy dashboard

## Implemented Algorithms

| Algorithm | Approach | Standard Time Complexity | Optimality |
|---|---|---|---|
| Brute Force | Exhaustive Search | O(n!) | Guaranteed |
| Nearest Neighbor | Greedy | O(n²) | Not Guaranteed |
| Held-Karp | Dynamic Programming | O(n² × 2ⁿ) | Guaranteed |
| Branch & Bound | Search and Pruning | Factorial worst-case search growth | Guaranteed |

Actual runtime depends on the implementation, input configuration, and system hardware.

## Dashboard Modules

### Overview
Introduces TSP, project objectives, and algorithmic approaches.

### Visualizer
Displays generated cities, calculated routes, animations, distance matrices, and route breakdowns.

### Comparison
Compares all four algorithms using identical city configurations.

### Performance
Analyzes execution time, route distance, search effort, speedup, optimality gap, and theoretical complexity.

### Experiment Lab
Evaluates algorithm scalability across different input sizes and multiple trials.

## Technologies Used

- Python 3.12
- Streamlit
- NumPy
- Pandas
- Plotly
- HTML and CSS
- Git and GitHub

## Installation and Setup

1. Clone this repository.
2. Open the project folder in VS Code.
3. Create a Python virtual environment:

       python -m venv .venv

4. Activate the virtual environment on Windows:

       .venv\Scripts\activate

5. Install the required dependencies:

       python -m pip install -r requirements.txt

6. Launch the application:

       python -m streamlit run app.py

## Project Structure

    TSP-Algorithm-Visualizer/
    ├── .streamlit/
    │   └── config.toml
    ├── algorithms/
    │   ├── brute_force.py
    │   ├── nearest_neighbor.py
    │   ├── held_karp.py
    │   └── branch_bound.py
    ├── utils/
    │   └── distance.py
    ├── visualizations/
    │   ├── route_plot.py
    │   ├── matrix_view.py
    │   ├── comparison_view.py
    │   ├── performance_view.py
    │   └── experiment_view.py
    ├── app.py
    ├── requirements.txt
    ├── .gitignore
    └── README.md

## Execution Limits

To maintain application responsiveness:

- Brute Force: Maximum 10 cities
- Nearest Neighbor: Maximum 15 cities
- Held-Karp: Maximum 15 cities
- Branch & Bound: Maximum 10 cities

## Real-World Applications

- Logistics and transportation
- Delivery route optimization
- Supply chain management
- Warehouse route planning
- Manufacturing optimization

## Project Limitations

- Uses simulated city coordinates.
- Uses Euclidean distances instead of actual road networks.
- Execution times depend on hardware and system load.
- Computationally expensive algorithms have input size restrictions.

## Testing

Manual functionality testing was performed to verify route generation, algorithm execution, distance calculations, visualization, comparison, experimental analysis, and CSV exports.

## Academic Information

**Course:** Design and Analysis of Algorithms (DAA)

**Department:** Computer Science

**University:** Salim Habib University

## Conclusion

This project demonstrates the trade-offs between computational efficiency, memory requirements, and solution optimality through the practical implementation and comparison of four algorithmic approaches to the Travelling Salesman Problem.