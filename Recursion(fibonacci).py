# CODE(no recursion)
print("no recursion")
n1 = 0
n2 = 1
print(n1)
print(n2)
for i in range(0, 5):
    print(n1 + n2)
    temp = n1
    n1 = n2
    n2 = temp + n2
#CODE(recursion)
print("recursion")
def fibseq(N):
    if N == 0 or N == 1:
        return N
    else:
        return fibseq(N-1) + fibseq(N-2)

print(fibseq(21))
