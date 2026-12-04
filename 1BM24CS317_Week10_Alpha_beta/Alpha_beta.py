
def alphabeta(node, alpha, beta, maximizing):
    global iteration

    if isinstance(node, int):
        iteration += 1
        print("Iteration", iteration, ": Leaf value =", node)
        return node

    if maximizing:
        value = float('-inf')

        for i, child in enumerate(node):
            value = max(value, alphabeta(child, alpha, beta, False))
            alpha = max(alpha, value)

            if alpha >= beta:
                iteration += 1
                print("Iteration", iteration, ": Pruned", node[i+1:])
                break

        return value

    else:
        value = float('inf')

        for i, child in enumerate(node):
            value = min(value, alphabeta(child, alpha, beta, True))
            beta = min(beta, value)

            if beta <= alpha:
                iteration += 1
                print("Iteration", iteration, ": Pruned", node[i+1:])
                break

        return value


# Take user input
values = list(map(int, input("Enter 8 leaf node values: ").split()))

if len(values) != 8:
    print("Please enter exactly 8 values.")
else:
    tree = [
        [[values[0], values[1]], [values[2], values[3]]],
        [[values[4], values[5]], [values[6], values[7]]]
    ]

    iteration = 0

    print("\nAlpha-Beta Pruning:\n")

    result = alphabeta(tree, float('-inf'), float('inf'), True)

    print("\nRoot Node Value:", result)

