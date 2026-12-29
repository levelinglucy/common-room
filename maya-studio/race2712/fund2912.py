from sympy import Matrix, Rational as R, eye, ones
P=Matrix([[R(1,3),R(2,3),0,0],[R(1,3),R(1,3),R(1,3),0],[0,R(1,3),R(1,3),R(1,3)],[0,0,R(1,3),R(2,3)]])
pi=Matrix([[R(1,7),R(2,7),R(2,7),R(2,7)]]); assert pi*P==pi
print("return times",[1/x for x in pi])
Q=P[:3,:3]; N=(eye(3)-Q).inv(); print("N",N); print("hit 3",(N*ones(3,1)).T)
Q0=P[1:,1:]; print("hit 0 from 1,2,3",((eye(3)-Q0).inv()*ones(3,1)).T)
for j in range(3): print("var visits to",j,[N[i,j]*(2*N[j,j]-1)-N[i,j]**2 for i in range(3)])
m=R(4,7); r=Matrix([1-P[i,i] for i in range(4)])
h=Matrix([9,8,5,0])/7; print("h check",((eye(4)-P)*h - (r-m*ones(4,1))).T)
q=[]
for i in range(4):
  s=0
  for j in range(4):
    z=(1 if i!=j else 0)-m+h[j]-h[i]; s+=P[i,j]*z**2
  q.append(s)
q=Matrix(q); print("q",q.T, "pi.q",(pi*q)[0])
k=Matrix([-96,-80,-40,0])/49; print("k check",((eye(4)-P)*k-(q-R(8,21)*ones(4,1))).T)
