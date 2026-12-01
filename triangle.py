A = [10, 2, 5, 1, 8, 20]

def solution(A):
    # sorted sorts the list in ascending order, where A is defined as this new list
    A = sorted(A)
    # the condition a+b>c satistifes the other conditions a+c>b and b+c>a, so only 1 needs to be checked.
    # the first 3 elements are checked to see if they satisfied a+b>c, if not, shift the value of a, b and c by 1
    # this does not miss any possible combinations of triangles, as the list is sorted in ascending order,
    # so the next 3 elements will be larger than the previous 3 elements.
    for i in range(len(A) - 2):
        # the condition is a+b>c, where a=A[i], b=A[i+1], c=A[i+2]
        if A[i] + A[i + 1] > A[i + 2]:
            # return 1 if the condiiton is satisfied
            return 1
    # return 0 if no triangular set of numbers is found
    return 0

print(solution(A))