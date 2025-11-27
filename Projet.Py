import numpy as np
T=300
P=50e5
R=8.314
a=0.3658
b=4.267e-5
A=1
B=-b-R*T/P
C=a/P
D=-a*b/P
coeff=[A ,B ,C ,D]
racines=np.roots(coeff)
print(racines)