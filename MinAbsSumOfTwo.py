A = [-8, 4, 5, -10, 3]

def solution(A):
    # sorted sorts the list in ascending order, where A is defined as this new list
    A = sorted(A)
    # the left and right indicate the index of the leftmost and rightmost elements in the list A
    left = 0
    right = len(A) - 1
    # the best variable the absolute value of sum of A[0] and A[-1]
    # which are the left and rightmost elements in the list A
    best = abs(A[0] + A[-1])
    # the while loop runs when the left index <= right index and stops once the left index > right index
    while left <= right:
        # the sum variable is the sum of A[left] and A[right]
        sum = A[left] + A[right]
        # if the absolute value of sum is less than the best variable
        # then the best variable is now defined as abs(sum)
        best = min(best, abs(sum))
        # if the sum > 0 then we are too far from 0, so we move the right index by 1 to the left
        if sum > 0:
            right -= 1
        # if the sum < 0 then we are too far from 0, so we move the left index by 1 to the right
        elif sum < 0:
            left += 1
        # if the sum == 0, then we found the smallest sum
        else:
            return 0
     # once the while loop ends, return the best which is the smallest abs(sum) of two elements in the list A
    return best

print(solution(A))