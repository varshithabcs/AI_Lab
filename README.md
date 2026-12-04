# AI_Lab
AI Lab – Week 1

Tic-Tac-Toe Game
Tic-Tac-Toe is a two-player game played on a 3×3 grid between a Human and a Computer. The players use X and O to mark their respective cells. The objective is to get three marks in a horizontal row, vertical column, or diagonal. The first player to achieve this wins. If all cells are filled and no player wins, the game ends in a draw.

This program implements the Tic-Tac-Toe game using the concept of a Game Tree, where each node represents a possible game state and each branch represents a player's move. This helps the computer choose its moves intelligently.

Vacuum Cleaner Agent
The Vacuum Cleaner Agent is a simple AI-based program that demonstrates how an intelligent agent works in an environment. It consists of two rooms, each of which may be clean or dirty, and a vacuum cleaner that can move between them.

The main goal of the agent is to clean both rooms. It senses the current room's condition, cleans it if it is dirty, and moves to the other room when necessary. The problem has eight possible states, based on the vacuum cleaner's location and the cleanliness of the two rooms.

This program demonstrates the working of a Goal-Based Agent, which takes actions to achieve a specific goal.

AI Concepts Used Game Tree: Represents all possible game states and moves in Tic-Tac-Toe. Goal-Based Agent: Takes actions to achieve a specific goal, such as cleaning both rooms. Conclusion

This lab demonstrates basic Artificial Intelligence concepts through the implementation of a Tic-Tac-Toe game using Game Tree concepts and a Vacuum Cleaner Agent using Goal-Based Agent concepts.

AI Lab – Week 2

8-Puzzle Problem Using Depth First Search (DFS)
The 8-Puzzle is a sliding puzzle consisting of a 3×3 board with eight numbered tiles and one blank space. The objective is to rearrange the tiles from the initial state to the specified goal state by sliding adjacent tiles into the blank space.

This program solves the 8-Puzzle problem using Depth First Search (DFS). DFS explores one path completely before backtracking and exploring other possible paths. It uses a search tree where each node represents a puzzle state and each branch represents a possible move.

Iterative Deepening Search (IDS)
Iterative Deepening Search (IDS), also known as Iterative Deepening Depth First Search (IDDFS), is a search algorithm that combines the advantages of Depth First Search (DFS) and Breadth First Search (BFS).

IDS repeatedly performs DFS with increasing depth limits until the goal state is found. It first searches at depth 0, then depth 1, depth 2, and continues until the solution is reached.

This algorithm provides the memory efficiency of DFS while finding the shallowest solution like BFS (when all moves have equal cost).

8-Puzzle Problem Using Iterative Deepening Search
In this implementation, the 8-Puzzle problem is solved using the IDS algorithm. The algorithm explores different puzzle states by moving the blank space up, down, left, or right.

At each iteration, the depth limit is increased until the goal state is reached. This helps find a solution while avoiding unnecessary deep searches.

AI Concepts Used Depth First Search (DFS): Explores one path completely before backtracking. Breadth First Search (BFS): Explores all neighboring states level by level. Iterative Deepening Search (IDS): Combines DFS with increasing depth limits to find the goal state. Conclusion

This lab demonstrates different search techniques in Artificial Intelligence by solving the 8-Puzzle problem using DFS and Iterative Deepening Search (IDS).

AI Lab – Week 3

8-Puzzle Problem Using A* Search Algorithm
The 8-Puzzle is a sliding puzzle consisting of a 3×3 board with eight numbered tiles and one blank space. The objective is to rearrange the tiles from the initial state to the specified goal state by sliding adjacent tiles into the blank space.

This program implements the A Search Algorithm* to solve the 8-Puzzle problem. A* is an informed search algorithm that finds an optimal path by evaluating the cost of reaching a state and the estimated cost of reaching the goal state.

The evaluation function is:

f(n) = g(n) + h(n)

Where:

g(n): Actual cost or depth of the node from the initial state. h(n): Estimated cost from the current state to the goal state. f(n): Total estimated cost of the solution path. 2. Heuristic Functions

A* Search uses heuristic functions to estimate how close the current state is to the goal state.

Case 1: Number of Tiles Out of Place

In this heuristic, the number of tiles that are not in their correct positions compared to the goal state is counted. The blank space is not included in the calculation.

Heuristic Function:

h(n) = Number of misplaced tiles

Case 2: Manhattan Distance Heuristic

The Manhattan Distance heuristic calculates the total distance of each tile from its correct position in the goal state. The distance is measured by adding the horizontal and vertical differences.

Heuristic Function:

h(n) = Σ (|Current Row - Goal Row| + |Current Column - Goal Column|)

The blank space is excluded from the calculation.

AI Concepts Used A Search Algorithm:* An informed search algorithm that finds an optimal solution using path cost and heuristic cost. Misplaced Tiles Heuristic: Calculates the number of tiles that are not in their correct positions. Manhattan Distance Heuristic: Calculates the total distance of misplaced tiles from their goal positions. Conclusion

This lab demonstrates the implementation of the A* Search Algorithm to solve the 8-Puzzle problem using two different heuristic functions: Number of Tiles Out of Place and Manhattan Distance. It helps understand how heuristic-based search algorithms efficiently find solutions to AI problems.

AI Lab – Week 4

N-Queens Problem Using Hill Climbing Search Algorithm
The N-Queens problem is a classic Artificial Intelligence problem in which N queens must be placed on an N×N chessboard such that no two queens attack each other.

In this implementation, the 4-Queens Problem is considered, where four queens must be placed on a 4×4 chessboard. No two queens should be in the same row, column, or diagonal.

Hill Climbing Search Algorithm
Hill Climbing is a local search algorithm that starts with an initial state and continuously moves towards a better neighboring state until the goal state is reached.

In this program, the Hill Climbing algorithm is used to solve the N-Queens problem by finding a configuration in which no two queens attack each other.

Working:

Start with an initial arrangement of queens on the chessboard. Calculate the cost of the current state. Generate neighboring states by changing the positions of queens. Calculate the cost of each neighboring state. Select a neighbor with a lower cost. Repeat the process until the cost becomes zero, indicating that no queens attack each other. 3. Cost Calculation

The cost function calculates the number of pairs of queens attacking each other. Queens attacking along rows, columns, or diagonals contribute to the total cost.

Goal State: The cost must be 0, which means no two queens attack each other.

Observation

The observation includes the cost calculation of the initial state and its neighboring states. The process is repeated by selecting better neighboring states until the goal configuration is achieved.

AI Concepts Used Hill Climbing: A local search algorithm that improves the current state by selecting better neighboring states. N-Queens Problem: A constraint satisfaction problem where no two queens should attack each other. Heuristic / Cost Function: Measures the number of attacking queen pairs to evaluate each state. Conclusion

This lab demonstrates the implementation of the Hill Climbing Search Algorithm to solve the 4-Queens problem. It helps understand local search techniques, heuristic-based cost calculations, and how an AI algorithm reaches a goal state by continuously improving the current configuration.

AI Lab – Week 5

8-Queens Problem Using Simulated Annealing
The 8-Queens problem is a classic Artificial Intelligence problem in which eight queens must be placed on an 8×8 chessboard such that no two queens attack each other. No two queens should be in the same row, column, or diagonal.

This program implements the Simulated Annealing Algorithm to solve the 8-Queens problem. Simulated Annealing is a probabilistic local search algorithm inspired by the cooling process of metals. It searches for an optimal solution by gradually improving the current state.

Simulated Annealing Algorithm
Simulated Annealing is an optimization technique that explores different possible states to find a solution. Unlike Hill Climbing, it can sometimes accept a worse neighboring state to avoid getting stuck in a local minimum.

Working:

Start with a random arrangement of eight queens on the chessboard. Calculate the cost of the current state. Generate a neighboring state by changing the position of a queen. Calculate the cost of the neighboring state. Accept the new state if it has a lower cost. Sometimes accept a worse state based on a probability determined by the temperature. Gradually decrease the temperature and continue searching until the goal state is reached or the stopping condition is met. 3. Cost Calculation

The cost function calculates the number of pairs of queens attacking each other along rows, columns, or diagonals.

Goal State: The cost must be 0, which means no two queens attack each other.

AI Concepts Used Simulated Annealing: A probabilistic optimization algorithm used to find solutions by exploring neighboring states. Local Search: Searches for a solution by moving between neighboring states. Heuristic / Cost Function: Calculates the number of attacking queen pairs. Temperature: Controls the probability of accepting worse neighboring states and gradually decreases during the search. Conclusion

This lab demonstrates the implementation of the Simulated Annealing Algorithm to solve the 8-Queens problem. It helps understand probabilistic search, optimization techniques, and how temperature-based exploration helps overcome local minima.

## Week 6 – Propositional Logic: Truth Table Enumeration

### Aim
To create a Knowledge Base (KB) using propositional logic and implement the Truth Table Enumeration algorithm to determine whether a given query is entailed by the Knowledge Base.

### Concepts Covered
- Propositional Logic
- Knowledge Base (KB)
- Logical Operators (AND, OR, NOT, IMPLIES)
- Truth Tables
- Models and Entailment
- Truth Table Enumeration Algorithm

### Given Knowledge Base

1. Q → P
2. P → ¬Q
3. Q ∨ R

### Queries
1. Does KB entail R?
2. Does KB entail R → P?
3. Does KB entail Q → R?

### Implementation
Implemented using Python with:
- `itertools.product()` to generate all possible truth-value combinations.
- Evaluating functions to evaluate individual logical statements.
- `evaluate_kb()` to evaluate the complete Knowledge Base.
- `evaluate_query()` to evaluate the given queries.
- `entails()` to determine propositional entailment.

### Results

| Query | Result |
|---|---|
| KB ⊨ R | True |
| KB ⊨ R → P | False |
| KB ⊨ Q → R | True |

The Knowledge Base is TRUE in two models.

### Conclusion
Successfully implemented the Truth Table Enumeration algorithm using Python and verified whether the given queries are entailed by the Knowledge Base.

# Unification Algorithm in First-Order Logic

## 1. Aim
To implement the Unification Algorithm in Python to find substitutions that make two First-Order Logic (FOL) expressions identical.

## 2. Introduction
Unification is a process used in First-Order Logic to determine whether two logical expressions can be made identical by replacing their variables with suitable terms.

It is commonly used in automated theorem proving, inference systems, and logic programming.

## 3. Key Concepts

- **Predicate:** Represents a property or relationship, such as `Eats`.
- **Variable:** Represents an unknown value that can be substituted, such as `x` or `y`.
- **Constant:** A fixed value representing a specific object, such as `John` or `Apple`.
- **Function:** A symbol that forms a term using arguments, such as `f(x)`.
- **Substitution:** Replacing a variable with another term.
- **MGU (Most General Unifier):** The least restrictive substitution that makes two expressions identical.

## 4. Algorithm
1. Take two logical expressions as input.
2. Check whether both expressions are identical.
3. If one expression is a variable, substitute it with the other term.
4. Perform the occurs check to avoid invalid substitutions.
5. If both expressions are compound expressions, check whether their predicate or function symbols match.
6. Check whether both expressions have the same number of arguments.
7. Recursively unify the corresponding arguments.
8. Return the substitution if successful; otherwise, return failure.

## 5. Implementation
The algorithm is implemented in Python using:
- Recursive function calls
- Dictionary for storing substitutions
- Tuple representation for predicates and functions
- Occurs check to prevent invalid substitutions

## 6. Test Cases

| Test Case | Expressions | Expected Result |
|---|---|---|
| 1 | `Eats(x, Apple)` and `Eats(Riya, y)` | Success |
| 2 | `P(x, y)` and `Q(a, b)` | Failure |
| 3 | `P(John, x)` and `P(Mary, y)` | Failure |
| 4 | `P(f(x), y)` and `P(f(John), Apple)` | Success |
| 5 | `P(x, x)` and `P(a, a)` | Success |
| 6 | `P(x)` and `P(f(x))` | Failure (Occurs Check) |

## 7. Sample Output

```text
Expression 1: ('Eats', 'x', 'Apple')
Expression 2: ('Eats', 'Riya', 'y')

Unification Successful
Substitution: {'x': 'Riya', 'y': 'Apple'}

Unified Expression 1: ('Eats', 'Riya', 'Apple')
Unified Expression 2: ('Eats', 'Riya', 'Apple')
```

## 8. Applications
- Automated theorem proving
- Logic programming
- Artificial Intelligence inference systems
- Knowledge representation
- Natural Language Processing

## 9. Conclusion
The Unification Algorithm successfully identifies suitable substitutions that make two First-Order Logic expressions identical. It also detects incompatible expressions using structural checks and the occurs check.
8. First-Order Logic (FOL) – Forward Chaining

Description:
Forward Chaining is a data-driven inference technique that starts with known facts and applies logical rules to derive new facts until the goal is reached or no more facts can be inferred.

Objective:

Represent facts and rules using predicates.

Apply inference rules to derive new facts.

Check whether a given goal can be proved.

Concepts Used:

First-Order Logic

Facts and Rules

Logical Inference

Forward Chaining

Sample Output:

Goal: Criminal(Robert)
Result: Goal Proved

9. First-Order Logic (FOL) – Resolution

Description:
Resolution is a rule of inference used in automated theorem proving. It converts logical statements into Conjunctive Normal Form (CNF) and uses the negation of the goal to derive a contradiction.

Objective:

Convert FOL statements into CNF.

Apply the resolution rule.

Prove the given goal by deriving an empty clause.

Concepts Used:

First-Order Logic

Conjunctive Normal Form (CNF)

Unification

Resolution

Proof by Contradiction

Sample Output:

Goal: Likes(John, Peanuts)
Result: Goal Proved
Empty Clause: □

10. Adversarial Search – Alpha-Beta Pruning

Description:
Alpha-Beta Pruning is an optimization technique used with the Minimax algorithm in adversarial search. It reduces the number of nodes evaluated by eliminating branches that cannot affect the final decision.

Objective:

Implement Alpha-Beta Pruning.

Find the optimal value of the root node in MAX mode.

Identify the branches that are pruned.

Display the final root value.

Concepts Used:

Adversarial Search

Minimax Algorithm

Alpha and Beta Values

MAX and MIN Nodes

Pruning

Sample Output:

Root Node Value: 5
Pruned Branches: [9], [0, -1]

Technologies Used

Programming Language: Python

Concepts: Artificial Intelligence, Logical Reasoning, Search Algorithms

How to Run

Clone this repository:

git clone <repository-url>

Open the project folder in VS Code or any Python IDE.

Run the required Python program:

python filename.py

Enter the required input when prompted.

Learning Outcomes

Understood logical reasoning using First-Order Logic.

Implemented Forward Chaining and Resolution techniques.

Learned how Alpha-Beta Pruning optimizes adversarial search.

Practiced implementing AI algorithms using Python.
