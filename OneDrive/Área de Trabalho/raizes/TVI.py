import sympy
from mpmath import mp

def bisection(fun,est1,est2,max_iter,error,tolerance=30):
    mp.dps = tolerance

    # cria uma função númerica a partir da função simbolica fun
    x = sympy.Symbol('x')
    f = sympy.lambdify(x, fun, 'mpmath')
    
    # avalia a função nas estimativas iniciais
    y_1 = f(est1)
    y_2 = f(est2)

    if est1 == est2: # avalia se há um intervalo
        print('Defina um intervalo válido   ')
        return

    elif (y_1/abs(y_1)) == (y_2/abs(y_2)): # avalia se há raiz no intervalo (não garantido)
        print('Não há garantia de raiz no intervalo determinado')
    
    else:
        it = 1 # iteração atual
        y = None # resultado da iteração
        err = float('inf') # erro relativo atual
        x_mid = 0 # ponto médio entre as estimativas

        prev_x = None  # guarda o ponto médio anterior
        print(f'Intervalo inicial: {est1}, {est2}')

        while (y != 0) and (it < max_iter+1) and (err >= (10**(-error)) * (error/abs(error))):
            x_mid = mp.mpf(((est1 + est2) / 2))

            y = f(x_mid)

            # calculo do erro relativo
            if it > 1:
                err = (abs(x_mid - prev_x) / abs(x_mid))

            print(1-tolerance)
            print(f'Iteração {it}: Ponto médio = {x_mid}; y = {y}; Erro relativo = {err}')
            if y == 0: # raiz encontrada
                print(f'Raiz encontrada: {x_mid}')
                return
            
            elif abs(y) < 10**(1-tolerance): # valor de y suficientemente proximo a zero, de acordo com a tolerancia estabelecida
                print('Tolerancia atingida')
                return

            elif y_1 * y < 0:  # raiz está entre est1 e x_mid
                est2 = mp.mpf(x_mid)
                y_2 = y

            else:  # raiz está entre x_mid e est2
                est1 = mp.mpf(x_mid)
                y_1 = y

            prev_x = mp.mpf(x_mid) # guarda o ponto médio anterior

            it += 1
        if err <= (10**(-error)) * (error/abs(error)):
            print(f'Raiz aproximada: {x_mid} com erro relativo de {err}')
        else:
            print('Máximo de iterações atingido')

#funcao = '5 + x**2 + x**3 - sin(x**3)' #escreva a função aqui
funcao = 'sin(x)' #escreva a função aqui
bisection(funcao,-11,5,1000,-1)