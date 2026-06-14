def minimax(depth, node, isMax, values):

    if depth == 3:
        return values[node]

    if isMax:
        left = minimax(depth + 1, node * 2, False, values)
        right = minimax(depth + 1, node * 2 + 1, False, values)

        return max(left, right)

    else:
        left = minimax(depth + 1, node * 2, True, values)
        right = minimax(depth + 1, node * 2 + 1, True, values)

        return min(left, right)


values = [3, 5, 2, 9, 12, 5, 23, 23]

result = minimax(0, 0, True, values)

print("Optimal Value:", result)
