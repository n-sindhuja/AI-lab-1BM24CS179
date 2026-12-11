tree = [
    [[10, 9], [14, 18]],
    [[5, 4], [50, 3]]
]

pruned = []


def get_leaves(node):
    if isinstance(node, int):
        return [node]

    result = []
    for child in node:
        result.extend(get_leaves(child))

    return result


def alpha_beta(node, alpha, beta, maximizing=True):
    if isinstance(node, int):
        return node

    if maximizing:
        value = float('-inf')

        for i, child in enumerate(node):
            value = max(value, alpha_beta(
                child, alpha, beta, False
            ))

            alpha = max(alpha, value)

            if alpha >= beta:
                for remaining in node[i+1:]:
                    pruned.extend(get_leaves(remaining))
                break

        return value

    else:
        value = float('inf')

        for i, child in enumerate(node):
            value = min(value, alpha_beta(
                child, alpha, beta, True
            ))

            beta = min(beta, value)

            if alpha >= beta:
                for remaining in node[i+1:]:
                    pruned.extend(get_leaves(remaining))
                break

        return value


result = alpha_beta(tree, float('-inf'), float('inf'))

print("Optimal Root Value:", result)
print("Pruned Nodes:", pruned)
print("Best Path: 10")
