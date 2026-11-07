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
# Linear Programming Optimization Model — Complete Interview Preparation

Your project is a good way to demonstrate Python, mathematical optimization, business problem-solving, and data visualization in an interview.

But first, understand the mathematics properly. There is an important issue in your project description: the stated optimal solution `(A = 20, B = 60)` is feasible, but it is not the maximum-profit solution.

For your model:

\\[ \text{Maximize } Z=40A+30B \\]

Subject to:

\\[ 2A+B\leq100,\quad A+B\leq80,\quad A,B\geq0 \\]

The optimal solution is actually:

\\[ \boxed{A=20,\ B=60,\ Z=\\$2,600} \\]

Correction: this is indeed optimal because both constraints intersect at that point, and the objective value is $2,600. The other feasible corner points are `(0, 80)` with $2,400 and `(50, 0)` with $2,000.

Now let's prepare the interview questions from basic to advanced.

## 1. Project introduction and explanation

Q1. Tell me about your optimization project.

Answer:\
I developed a business optimization model using Linear Programming in Python. The project represents a factory that manufactures two products, A and B. Each product generates a different profit and consumes machine and labor hours. My objective was to determine the optimal production quantities that maximize total profit while staying within the available resources. I used Python and PuLP to formulate and solve the optimization problem and Matplotlib to visualize the feasible region and optimal solution.

Q2. What business problem does your project solve?

It helps a company decide how many units of each product to manufacture when resources are limited, so that total profit is maximized.

Q3. Why did you choose this project?

I chose it because it demonstrates how mathematical optimization can solve practical business problems, especially production planning, resource allocation, and profit maximization.

Q4. What is the main objective of your project?

To maximize profit:

\\[ Z=40A+30B \\]

Q5. What are the inputs and outputs?

- Inputs: Profit per unit, machine hours, labor hours, and resource availability.
- Outputs: Optimal quantities of products A and B and maximum achievable profit.

## 2. Linear Programming fundamentals

Q6. What is Linear Programming (LP)?

Linear Programming is a mathematical optimization technique used to maximize or minimize a linear objective function subject to linear constraints.

Q7. What are the main components of an LP problem?

1. Decision variables
2. Objective function
3. Constraints
4. Non-negativity restrictions

Q8. What are decision variables in your project?

`A` and `B` represent the number of units of products A and B that the factory should produce.

Q9. What is an objective function?

It is the mathematical expression representing the goal of the optimization problem. In my project, it is:

\\[ \max Z=40A+30B \\]

Q10. What are constraints?

Constraints are limitations or restrictions on available resources. Here:

- Machine hours: \\(2A+B\leq100\\)
- Labor hours: \\(A+B\leq80\\)

Q11. What is a feasible solution?

Any solution that satisfies all the constraints and non-negativity conditions.

Q12. What is a feasible region?

The set of all possible combinations of decision variables that satisfy every constraint.

Q13. What is an optimal solution?

A feasible solution that gives the best possible value of the objective function.

Q14. What is the difference between feasible and optimal solutions?

A feasible solution satisfies the constraints. An optimal solution satisfies the constraints and also maximizes or minimizes the objective function.

Q15. What is a non-negativity constraint?

It ensures decision variables cannot have negative values:

\\[ A,B\geq0 \\]

Q16. Why is Linear Programming called linear?

Because both the objective function and all constraints are linear expressions of the decision variables.

## 3. Mathematical and numerical questions

Q17. How did you calculate the optimal values of A and B?

At the optimal intersection, both resource constraints are binding:

\\[ 2A+B=100 \\]

\\[ A+B=80 \\]

Subtracting the second equation from the first:

\\[ A=20 \\]

Substituting:

\\[ 20+B=80 \Rightarrow B=60 \\]

Q18. How did you calculate maximum profit?

\\[ Z=40(20)+30(60) \\]

\\[ Z=800+1800=\boxed{2600} \\]

Q19. How many machine hours are used?

\\[ 2(20)+60=100 \\]

All 100 machine hours are used.

Q20. How many labor hours are used?

\\[ 20+60=80 \\]

All 80 labor hours are used.

Q21. What are binding constraints?

A constraint is binding when it is satisfied as an equality at the optimal solution. Both resource constraints are binding in this project.

Q22. What are slack variables?

Slack variables represent unused resources in a less-than-or-equal-to constraint.

For example:

\\[ 2A+B+S_1=100 \\]

\\[ A+B+S_2=80 \\]

At the optimal solution, both slack values are zero.

Q23. What happens if machine hours increase?

The optimal production plan and profit may change. The exact effect depends on the allowable sensitivity range and the other constraints.

Q24. What happens if the profit per unit of Product A changes?

The objective function changes, which may change the optimal production mix. The feasible region remains unchanged if only the profit coefficients change.

Q25. What is an unbounded solution?

An LP problem is unbounded if the objective can improve indefinitely without violating the constraints.

Q26. What is an infeasible solution?

An LP problem is infeasible if no combination of decision variables satisfies all constraints simultaneously.

## 4. Python, PuLP and implementation questions

Q27. What is PuLP?

PuLP is a Python library used to formulate and solve Linear Programming and Mixed-Integer Linear Programming problems.

Q28. Why did you use PuLP?

It allows me to define decision variables, objective functions, constraints, and solve optimization problems without manually implementing an LP algorithm.

Q29. What is the difference between PuLP and NumPy?

- PuLP: Formulates and solves optimization problems.
- NumPy: Performs numerical calculations and array operations.

Q30. What is Matplotlib used for in your project?

Matplotlib is used to visualize the constraint lines, feasible region, and optimal production point.

Q31. Which solver does PuLP use?

PuLP can work with different optimization solvers. A common default bundled solver is CBC (Coin-or Branch and Cut). The actual solver depends on the configuration and installation.

Q32. What does `LpMaximize` mean?

It tells PuLP that the objective is to maximize rather than minimize.

Q33. What does `LpVariable` do?

It creates a decision variable for the optimization problem.

Q34. What does `prob +=` mean in PuLP?

It adds an objective function or a constraint to the optimization model.

Q35. What does `LpStatus` represent?

It provides the solver status, such as Optimal, Infeasible, Unbounded, or Not Solved.

Q36. How do you extract the optimal values?

Using `pulp.value(A)` and `pulp.value(B)` after solving the model.

Q37. Can you explain the implementation with code?

A simplified implementation looks like this:

```
import pulp# Create optimization problemmodel = pulp.LpProblem(    "Factory_Production",    pulp.LpMaximize)# Decision variablesA = pulp.LpVariable("Product_A", lowBound=0)B = pulp.LpVariable("Product_B", lowBound=0)# Objective functionmodel += 40*A + 30*B# Constraintsmodel += 2*A + B <= 100model += A + B <= 80# Solvemodel.solve()# Display resultsprint("Status:", pulp.LpStatus[model.status])print("Product A:", pulp.value(A))print("Product B:", pulp.value(B))print("Maximum Profit:", pulp.value(model.objective))
```

Expected output:

```
Status: Optimal
Product A: 20.0
Product B: 60.0
Maximum Profit: 2600.0
```

Q38. What happens if the solver returns Infeasible?

It means no solution satisfies all the constraints. I would inspect the resource limits, decision-variable restrictions, and constraint definitions.

Q39. Can this project work without PuLP?

Yes. For a small two-variable LP, I could solve the equations and evaluate the feasible corner points manually. For larger problems, an optimization solver is much more practical.

## 5. Business and analytical questions

Q40. What is resource allocation?

Resource allocation means distributing limited resources, such as labor, machine time, and raw materials, among different activities to achieve a business objective.

Q41. Where is Linear Programming used in real businesses?

- Manufacturing and production planning
- Transportation and logistics
- Supply chain management
- Workforce scheduling
- Portfolio optimization
- Advertising budget allocation
- Inventory management

Q42. How can a factory use your project?

A factory can enter its available resources, product profits, and resource consumption rates to calculate a suitable production plan.

Q43. What is the difference between maximizing and minimizing?

Maximization seeks the highest possible objective value, such as profit. Minimization seeks the lowest possible value, such as transportation cost.

Q44. What is sensitivity analysis?

Sensitivity analysis studies how changes in model parameters affect the optimal solution and objective value.

Q45. What is a shadow price?

A shadow price represents the marginal change in the optimal objective value when the right-hand side of a constraint increases by one unit, within the applicable sensitivity range.

For this model:

| Resource     | Shadow price |
| ------------ | ------------ |
| Machine hour | $10          |
| Labor hour   | $20          |

This means one additional machine hour could increase maximum profit by $10, and one additional labor hour by $20, provided the current optimal basis remains valid.

Q46. What does a zero shadow price mean?

It generally means that an additional unit of that resource does not improve the objective value at the current solution, within the relevant sensitivity range.

Q47. What is the difference between a constraint and a decision variable?

A decision variable is something the business chooses. A constraint is a limitation on that choice.

Q48. Why might a business not always produce the mathematically optimal quantity?

Real-world considerations may include demand limits, integer production quantities, storage, raw-material availability, product quality, and delivery commitments. These must be included in the model.

## 6. Advanced optimization questions

Q49. What is Integer Linear Programming (ILP)?

It is an optimization problem in which some or all decision variables must take integer values.

Q50. What is Mixed-Integer Linear Programming (MILP)?

It is an LP-based optimization problem where some variables are integers and others can be continuous.

Q51. Why might your factory model need integer programming?

Because products are often manufactured in whole units. If fractional production quantities are not allowed, I would define A and B as integer variables.

Q52. What is the difference between LP and MILP?

LP allows continuous decision variables, while MILP includes integer or binary decision variables.

Q53. What is the Simplex method?

The Simplex method is an algorithm used to solve Linear Programming problems by moving between feasible corner points to find an optimal solution.

Q54. What is the graphical method?

It is a method of solving two-variable LP problems by plotting constraints, identifying the feasible region, and evaluating its corner points.

Q55. Can your model handle more than two products?

Yes. I can introduce additional decision variables and resource constraints. The graphical method becomes difficult to visualize, but PuLP can still solve the model.

Q56. What is a dual problem?

Every Linear Programming problem has an associated dual problem. The dual provides another mathematical perspective on the original optimization problem, often interpreting resource constraints through their marginal values.

Q57. What are reduced costs?

Reduced costs indicate how much an objective coefficient of a non-basic variable must improve before that variable can become attractive in the current optimal solution. The exact interpretation depends on the solver's sign convention.

Q58. What assumptions does Linear Programming make?

1. Linearity and proportionality
2. Additivity
3. Divisibility of decision variables
4. Certainty of model coefficients
5. Non-negativity, when specified

Q59. What is the limitation of your project?

The current model assumes fixed profits and resource consumption per unit. It also does not consider changing market demand, production setup costs, uncertainty, or other operational constraints.

Q60. How would you improve this project?

I would add more products and resources, integer constraints, demand limits, sensitivity analysis, and a Streamlit interface for users to enter business parameters dynamically.

## 7. Tricky questions interviewers may ask

These questions test whether you understand the project or merely copied the code.

Q61. Why is Product A not more profitable to produce if its profit is higher?

Product A generates $40 per unit but consumes two machine hours. Product B generates $30 per unit and consumes only one machine hour. Product B therefore generates more profit per machine hour.

- Product A: $40 / 2 = $20 per machine hour.
- Product B: $30 / 1 = $30 per machine hour.

However, both machine and labor constraints matter, so we must optimize the complete model rather than compare only one resource.

Q62. Why is the solution A = 20 and B = 60 optimal?

Because it is the intersection of both binding constraints and produces the highest objective value among the feasible corner points.

Q63. What if Product B's profit increases from $30 to $45?

The new objective becomes:

\\[ Z=40A+45B \\]

The feasible region remains the same, but the optimal solution may change. In this particular case, producing 80 units of B gives a profit of $3,600, which is better than the original solution.

Q64. What if the machine hours decrease from 100 to 80?

The original production plan is no longer feasible. The optimization model must be solved again with the revised machine constraint.

Q65. What if there is a maximum demand of 50 units for Product B?

Add a new constraint:

\\[ B\leq50 \\]

The model will calculate the best production combination under this additional restriction.

Q66. What if the factory must produce at least 10 units of Product A?

Add:

\\[ A\geq10 \\]

Q67. What if the factory cannot produce fractional units?

Use integer decision variables in PuLP:

```
A = pulp.LpVariable("A", lowBound=0, cat="Integer")B = pulp.LpVariable("B", lowBound=0, cat="Integer")
```

Q68. Can an LP have multiple optimal solutions?

Yes. If the objective function is parallel to a binding edge of the feasible region, multiple feasible points may produce the same optimal objective value.

Q69. Does an optimal solution always use all available resources?

No. Some resources may remain unused. Only binding constraints are fully utilized.

Q70. What is the difference between optimization and prediction?

Prediction estimates what may happen using historical or other data. Optimization determines the best decision under a defined objective and constraints.

## 8. HR and project ownership questions

Q71. What was your individual contribution?

I formulated the business problem mathematically, defined decision variables, created the objective function and constraints, implemented the model in Python using PuLP, and interpreted the results through numerical output and visualization.

Q72. What was the biggest challenge?

Translating a real-world business problem into mathematical constraints correctly. I needed to ensure that each product's resource consumption and the available resource limits were represented accurately.

Q73. What did you learn from this project?

I learned how to convert business requirements into mathematical models, solve optimization problems using Python, interpret solver results, and understand the value of resource allocation.

Q74. If you had more time, what would you add?

I would add an interactive dashboard, demand forecasting, integer programming, and sensitivity analysis so that users could test different production scenarios.

Q75. How is this project relevant to a Data Analyst role?

It demonstrates analytical thinking, mathematical modeling, Python programming, data interpretation, and the ability to translate business requirements into actionable decisions.

Q76. How is this project relevant to a Data Scientist role?

Optimization is an important part of decision science. Data Scientists can use predictive models to estimate demand or costs and optimization models to recommend the best decisions.

Q77. What would happen if your input data were incorrect?

The solver could still return an optimal solution mathematically, but that solution would not necessarily be useful in reality. Input validation and business-data verification are essential.

Q78. How would you validate your results?

I would check the solver status, manually substitute the solution into every constraint, recalculate the objective value, and compare the feasible corner points.

Q79. What is the difference between a mathematical optimum and a business optimum?

A mathematical optimum is best under the assumptions and constraints in the model. A business optimum also needs to account for practical considerations that may not have been modeled.

Q80. Explain your project in 30 seconds.

I developed a Linear Programming-based factory production optimization model using Python and PuLP. The objective was to maximize profit from two products while satisfying machine-hour and labor-hour constraints. The model identified an optimal production plan of 20 units of Product A and 60 units of Product B, achieving a maximum profit of $2,600. I also used Matplotlib to visualize the feasible region and optimal point.

# 9. Live interview practice session

Now let's test whether you can answer without memorizing.

Rules:

- I will act as the interviewer.
- You answer one question at a time.
- I will score your answer out of 10.
- I will point out incorrect concepts, missing details, and weak explanations.
- I will give you an improved interview-ready answer.
- Questions will gradually become more difficult.

Mock interview

Basic

Question 1 of 8

13% completed

## Tell me about your Linear Programming Optimization project.

Show hint

Submit answer for evaluation

PreviousNext question

Start with Question 1. Answer as if you are speaking to a real interviewer, not reading a prepared script.
🧑‍💻 Author
Nilay Ghosh
B.Tech CSE (6th Semester), MAKAUT University
Subject: Data Science — Task-4 Optimization Model
