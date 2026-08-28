#exercio 5 
a: int = 0
b: int = 0
c: int = 0
x1: int = 0
x2: int = 0
#inicio
a = int(input('insira o coeficiente a: ' ))
b = int(input('insira o coeficiente b: ' ))
c = int(input('insira o coeficiente c: ' ))
x1 = (-b + (((b*b) - 4 * a * c) ** 0.5))//(2 * a)
x2 = (-b - (((b*b) - 4 * a * c) ** 0.5))//(2 * a)
print ('raiz 1 =',x1)
print ('raiz 2 =',x2)
#fim
