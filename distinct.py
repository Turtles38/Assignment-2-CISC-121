A = [2,1,1,2,3,1]

def solution(A):
    # the set function removes all duplicates from the list
    # the len function counts the number of elements in the set
    return len(set(A))

print(solution(A))