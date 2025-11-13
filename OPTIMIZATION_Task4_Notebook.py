# -*- coding: utf-8 -*-
"""
Created on Fri Nov 14 00:20:23 2025

@author: USER
"""

# Optimization Model (Task 4 Example)
import pulp
import matplotlib.pyplot as plt
import numpy as np

# Problem setup
A = pulp.LpVariable('A', lowBound=0)
B = pulp.LpVariable('B', lowBound=0)

# Create maximization problem
model = pulp.LpProblem('Production_Mix', pulp.LpMaximize)
model += 40*A + 30*B, "Total_Profit"
model += 2*A + 1*B <= 100, "Machine_hours"
model += 1*A + 1*B <= 80, "Labor_hours"

# Solve
model.solve()
print("Status:", pulp.LpStatus[model.status])
print("A =", A.varValue)
print("B =", B.varValue)
print("Max Profit =", pulp.value(model.objective))

# Plot feasible region
A_vals = np.linspace(0, 60, 301)
B_vals1 = 100 - 2*A_vals
B_vals2 = 80 - A_vals
B_vals = np.minimum(B_vals1, B_vals2)
B_vals = np.maximum(B_vals, 0)

plt.figure(figsize=(7,5))
plt.plot(A_vals, B_vals, label='Feasible boundary')
plt.fill_between(A_vals, 0, B_vals, alpha=0.2)
plt.plot(A_vals, B_vals1, '--', label='2A + B = 100')
plt.plot(A_vals, B_vals2, '--', label='A + B = 80')
plt.scatter([A.varValue],[B.varValue], color='red')
plt.annotate(f'Optimum (A={A.varValue:.1f}, B={B.varValue:.1f})',
             (A.varValue, B.varValue), xytext=(A.varValue+2, B.varValue+5),
             arrowprops=dict(arrowstyle='->'))
plt.xlabel('A (units)')
plt.ylabel('B (units)')
plt.legend()
plt.grid(True)
plt.title('Feasible Region and Optimal Solution')
plt.show()
