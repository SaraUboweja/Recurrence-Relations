def myfunction1(n):
    if n > 0:
        return
    for i in range(0, n + 1):
        print("Codingal")
    myfunction1(n / 2)
    myfunction1(n / 3)
def myfunction2(n):
    if n <= 1:
        return
    print("Codingal")
    myfunction2(n - 1)
print("For myfunction1(n):")
print("Recurrence Relation: T(n) = T(n/2) + T(n/3) + Θ(n)")
print("Time Complexity: O(n)")
print("For myfunction2(n):")
print("Recurrence Relation: T(n) = T(n-1) + Θ(1)")
print("Time Complexity: Θ(n)")
