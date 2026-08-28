#exercicio 17
tp: float = 0.0
vm: float = 0.0
kr: float = 0.0
lg: float = 0.0
#inicio
tp = float(input('qual foi o tempo do percurso em horas? '))
vm = float(input('qual foi a velocidade media do percurso em km? '))
kr = vm * tp
lg = kr / 12
print('o total de litros gastos foi', lg, '.')
#fim