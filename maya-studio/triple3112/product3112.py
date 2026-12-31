n=84
E={0,1,3,8,15,17,24,28,29,36,49,52,56,63,64,73,77,80}
F={0,3,7,8,15,17,24,28,29,31,36,43,52,56,63,64,77,80}
def tri(X): return [[sum(1 for x in X if (x+a)%n in X and (x+b)%n in X) for b in range(n)] for a in range(n)]
print(tri(E)==tri(F))
imgs=[{(s*x+t)%n for x in E} for s in (1,-1) for t in range(n)]
print(any(I==F for I in imgs))
# CRT check
A={0,1,3,4,5,8};C={0,1,3}
print(E=={x for x in range(n) if x%12 in A and x%7 in C})
