# 🧮 Optimization Model — Business Problem using Linear Programming

## 📌 Overview
This project demonstrates how to solve a **business optimization problem** using **Linear Programming (LP)** in Python.  
It was developed as part of the Data Science assignment’s **Task-4: Optimization Model** requirement.

The example problem models a **factory production mix** to maximize profit under limited resources (machine and labor hours).

---

## 🧠 Problem Description
A company produces two products: **A** and **B**.

| Parameter | Product A | Product B |
|------------|------------|-----------|
| Profit per unit | $40 | $30 |
| Machine hours used | 2 | 1 |
| Labor hours used | 1 | 1 |

### Available Resources
- Total Machine Hours = 100  
- Total Labor Hours = 80  

### Objective
Maximize profit:

\[
\text{Maximize } Z = 40A + 30B
\]

### Subject to constraints
\[
\begin{cases}
2A + B \leq 100 \\
A + B \leq 80 \\
A, B \geq 0
\end{cases}
\]

---

## ⚙️ Technologies Used
- **Python 3.x**
- **PuLP** – Linear Programming solver
- **NumPy** – Numerical calculations
- **Matplotlib** – Visualization

---

## 🚀 How to Run (in Spyder or any IDE)

1. **Create / activate environment**
   ```bash
   conda activate ml_env
Install dependencies

bash
Copy code
pip install -r requirements.txt
Run the script

Open optimization_model.py (or untitled1.py) in Spyder

Press F5 to run

Output

makefile
Copy code
Status: Optimal
A = 20.0
B = 60.0
Max Profit = 2600.0
A plot will show the feasible region and the optimal point (A=20, B=60).

📈 Insights
The optimal production plan is 20 units of Product A and 60 units of Product B.

The maximum achievable profit is $2,600.

Both machine and labor resources are fully utilized (binding constraints).

Shadow prices (dual values) can be interpreted as the marginal value of additional resources.

🧩 Future Enhancements
Extend to integer or mixed-integer programming.

Add more products and resource constraints.

Integrate sensitivity analysis.

Build a Streamlit or Flask interface for dynamic parameter input.

🧑‍💻 Author
Nilay Ghosh
B.Tech CSE (6th Semester), MAKAUT University
Subject: Data Science — Task-4 Optimization Model