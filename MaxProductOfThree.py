A = [-3, -1, 2, -2, 5, 6]

def solution(A):
    # sorted sorts the list in ascending order, where A is defined as this new list
    A = sorted(A)
    # the max is either the 3 largest elements, or the 2 smallest (most negative) times the largest
    return max(A[0] * A[1] * A[-1], A[-1] * A[-2] * A[-3])

print(solution(A))