from django.shortcuts import render
import numpy as np
from cmath import *
import cmath
from fractions import Fraction
import os
import json
import subprocess
import re
import math

def index(request):
    return render(request, 'raizes_app/Home.html')

def adicionar_asterisco(texto):
    return re.sub(r'(\d)([a-zA-Z])', r'\1*\2', texto)

def home(request):
    return render(request, 'raizes_app/principal.html')

def limpa_nome(nome):
    return re.sub(r'[<>:"/\\|?*]', '_', nome)

def calcula_raizes(request):
    print("Iniciando cálculo de raízes...")
    raizes = []
    error_message = None
    
    if request.method == 'POST':
        try:
            # Obter dados do formulário
            funcao = request.POST.get('funcao', '').strip().lower()
            erro = request.POST.get('erro', '0.01')
            _ini_ = request.POST.get('estimativa1', '')
            _final = request.POST.get('estimativa2', '')
            
            # Validações básicas
            if not funcao:
                error_message = "Por favor, digite uma função."
                return render(request, 'raizes_app/principal.html', {
                    "error": error_message
                })
            
            if not _ini_ or not _final:
                error_message = "Por favor, digite ambos os intervalos."
                return render(request, 'raizes_app/principal.html', {
                    "error": error_message
                })
            
            # Converter para números
            try:
                ini_ = float(_ini_)
                final = float(_final)
            except ValueError:
                error_message = "Os intervalos devem ser números válidos."
                return render(request, 'raizes_app/principal.html', {
                    "error": error_message
                })
            
            # Processar função
            funcao = adicionar_asterisco(funcao)
            
            # Buscar raízes
            raizes = buscar_raizes(ini_, final, erro, funcao)
            
            # Tentar gerar animação Manim
            output_path = None
            try:
                if raizes and not any("erro" in str(r).lower() for r in raizes):
                    print(f"Tentando gerar animação para função: {funcao}")
                    output_path = gerar_animacao(funcao, raizes, _ini_, _final, erro)
                    print(f"Resultado da animação: {output_path}")
            except Exception as e:
                print(f"Erro ao tentar gerar animação: {e}")
                output_path = None
            
            return render(request, 'raizes_app/principal.html', {
                "raizes": raizes,
                "erro": erro,
                "funcao": funcao,
                "ini": _ini_,
                "fim": _final,
                "grafico": output_path,
                "success": True if raizes and not any("erro" in str(r).lower() for r in raizes) else False
            })
            
        except Exception as e:
            error_message = f"Erro no cálculo: {str(e)}"
            return render(request, 'raizes_app/principal.html', {
                "error": error_message
            })
    
    return render(request, 'raizes_app/principal.html')

def buscar_raizes(ini_, final, erro, funcao):
    """Buscar raízes no intervalo especificado"""
    raizes = []
    me = min(ini_, final)
    ma = max(ini_, final)
    ac = False
    
    # Ajustar passo baseado no tamanho do intervalo
    passo = max(0.1, (ma - me) / 100)
    
    while me <= ma:
        va = me
        me += passo
        
        try:
            fi = Funcao(va, funcao)
            fd = Funcao(me, funcao)
            
            # Verificar se há mudança de sinal
            if isinstance(fi, (int, float)) and isinstance(fd, (int, float)):
                if fd * fi < 0:
                    raiz = encontrar_raiz(float(va), float(me), erro, funcao, fi)
                    if raiz:
                        ini, fim, qnt, erru, raix = raiz
                        raizes.append(f"{raix:.10f}")
                        ac = True
                        print(f"Raiz encontrada entre {va:.4f} e {me:.4f}: {raix:.10f}")
        except Exception as e:
            print(f"Erro ao avaliar função em {va}: {e}")
            continue
    
    if not ac:
        raizes = ["Nenhuma raiz encontrada no intervalo especificado"]
    
    return raizes

def Funcao(x, funcao):
    """Função melhorada para avaliar expressões matemáticas"""
    try:
        # Verificar se x é zero ou muito próximo de zero
        if abs(x) < 1e-10:
            x = 0.00000000001
        
        # Dicionário completo de funções matemáticas
        todas_fun = {
            'x': x,
            # Funções trigonométricas
            'sen': math.sin,
            'sin': math.sin,
            'cos': math.cos,
            'tan': math.tan,
            'sec': lambda x: 1/math.cos(x),
            'csc': lambda x: 1/math.sin(x),
            'cot': lambda x: 1/math.tan(x),
            
            # Funções trigonométricas inversas
            'asin': math.asin,
            'acos': math.acos,
            'atan': math.atan,
            'arcsin': math.asin,
            'arccos': math.acos,
            'arctan': math.atan,
            
            # Funções hiperbólicas
            'sinh': math.sinh,
            'cosh': math.cosh,
            'tanh': math.tanh,
            'sech': lambda x: 1/math.cosh(x),
            'csch': lambda x: 1/math.sinh(x),
            'coth': lambda x: 1/math.tanh(x),
            
            # Funções hiperbólicas inversas
            'asinh': math.asinh,
            'acosh': math.acosh,
            'atanh': math.atanh,
            'arcsinh': math.asinh,
            'arccosh': math.acosh,
            'arctanh': math.atanh,
            
            # Funções logarítmicas
            'log': math.log10,
            'ln': math.log,
            'log2': lambda x: math.log(x, 2),
            
            # Funções exponenciais
            'exp': math.exp,
            'e': math.e,
            
            # Funções de potência e raiz
            'sqrt': math.sqrt,
            'raiz': math.sqrt,
            'cbrt': lambda x: x**(1/3),
            
            # Constantes matemáticas
            'pi': math.pi,
            'π': math.pi,
            'e': math.e,
            'inf': float('inf'),
            'infty': float('inf'),
            
            # Funções de valor absoluto e sinal
            'abs': abs,
            'fabs': math.fabs,
            'sign': lambda x: 1 if x > 0 else (-1 if x < 0 else 0),
            
            # Funções de arredondamento
            'floor': math.floor,
            'ceil': math.ceil,
            'round': round,
            
            # Funções gama e fatorial
            'gamma': math.gamma,
            'factorial': math.factorial,
        }
        
        # Avaliar a expressão
        result = eval(funcao, {"__builtins__": {}}, todas_fun)
        
        # Verificar se o resultado é válido
        if isinstance(result, (int, float)) and math.isfinite(result):
            return result
        else:
            return float('nan')
            
    except ZeroDivisionError:
        return float('nan')
    except ValueError as e:
        print(f"Erro de valor na expressão: {e}")
        return float('nan')
    except SyntaxError as e:
        print(f"Erro de sintaxe na expressão: {e}")
        return float('nan')
    except Exception as e:
        print(f"Erro geral ao avaliar a expressão: {e}")
        return float('nan')

def encontrar_raiz(a, b, error, funcao, fi):
    """Método da bissecção melhorado"""
    va = a
    vb = b
    cnt = 0
    c = 0
    erro = float(error)
    
    while True:
        c = (a + b) / 2
        
        try:
            fc = Funcao(c, funcao)
            
            if not math.isfinite(fc):
                break
                
            e = abs(b - a)
            if e < erro:
                break
                
            if fi * fc < 0:
                b = c
            else:
                a = c
                
            cnt += 1
            if cnt > 10000:  # Limite de iterações
                break
                
        except Exception:
            break
    
    return va, vb, cnt, e, c

def gerar_animacao(funcao, raizes, ini_, final, erro):
    """Gerar animação Manim de alta qualidade"""
    try:
        # Nome do arquivo baseado na função
        nome_arquivo = limpa_nome(funcao)
        output_path = f"media/videos/manin/1080p60/{nome_arquivo}.mp4"
        
        # Criar diretório se não existir
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        # Verificar se o vídeo já existe
        if os.path.exists(output_path):
            print(f"Vídeo já existe: {output_path}")
            return output_path
        
        # Preparar parâmetros para o Manim
        parametros = {
            "intervalos": [ini_, final],
            "funcao": funcao,
            "raizes": raizes,
            "precisao": erro,
        }
        
        # Salvar parâmetros
        json_path = os.path.join(os.path.dirname(__file__), "parametros.json")
        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(parametros, f, ensure_ascii=False, indent=2)
        
        # Executar Manim com configurações mais simples
        manim_script = os.path.join(os.path.dirname(__file__), "manin.py")
        
        # Comando Manim simplificado
        cmd = [
            "manim",
            "-ql",  # Baixa qualidade para teste
            "--format", "mp4",
            manim_script,
            "VisualizarRaizesManim",
            "-o", nome_arquivo
        ]
        
        # Executar o comando
        print(f"Executando comando: {' '.join(cmd)}")
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        
        print(f"Return code: {result.returncode}")
        print(f"Stdout: {result.stdout}")
        print(f"Stderr: {result.stderr}")
        
        if result.returncode == 0:
            if os.path.exists(output_path):
                print(f"Vídeo gerado com sucesso: {output_path}")
                return output_path
            else:
                print(f"Vídeo não foi criado em: {output_path}")
                return None
        else:
            print(f"Erro ao gerar animação: {result.stderr}")
            return None
            
    except subprocess.TimeoutExpired:
        print("Timeout ao gerar animação")
        return None
    except Exception as e:
        print(f"Erro ao gerar animação: {e}")
        return None