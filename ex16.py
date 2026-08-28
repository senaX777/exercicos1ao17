#exercicio 16
ht: float = 0.0
t: float = 0.0
vb: float = 0.0
vl: float = 0.0
nd: float = 0.0
pd: float = 0.0
vh: float = 0.0
#inicio
ht = float(input('insira o numero de horas trabalhadas '))
vh = float(input('insira o valor recebido por hora '))
pd = float(input('insira o percentual de desconto '))
nd = float(input('insira o numero de dependentes '))
vb = ht * vh
vl = vb - (vb * (pd / 100))
t = vl + (nd * 100)
print('o salario a receber é de', t, 'reais.')
#fim