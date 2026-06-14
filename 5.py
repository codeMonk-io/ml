def alphabeta(depth, node, alpha, beta, isMax, values):

    if depth == 3:
        return values[node]

    if isMax:
        best = float('-inf')
        for i in range(2):
            val = alphabeta(depth + 1,node * 2 + i, alpha, beta, False, values)
            best = max(best, val)
            alpha = max(alpha, best)
            if beta <= alpha:
                break
        return best

    else:
        best = float('inf')
        for i in range(2):
            val = alphabeta(
                depth + 1, node * 2 + i,alpha,beta,True,values
            )
            best = min(best, val)
            beta = min(beta, best)
            if beta <= alpha:
                break

        return best
    
values = [3, 5, 2, 9, 12, 5, 23, 23]
result = alphabeta( 0 , 0,float('-inf'),float('inf'),True, values )
print("Optimal Value:", result)
