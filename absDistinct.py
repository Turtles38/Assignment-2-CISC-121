A=[-1,1,-2,2,3,-3,-17]

def solution(A):
    # A is redefined as the list of absolute values of the original list A
    A = [abs(x) for x in A]
    # the set function removes all duplicates from the list
    # the len function counts the number of elements in the set
    return len(set(A))

print(solution(A))

