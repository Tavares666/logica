#!/usr/bin/env python
"""
Script de teste para verificar se a aplicação está funcionando
"""

import os
import sys
import django

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'raizes.settings')
django.setup()

from raizes_app.views import Funcao, buscar_raizes, gerar_animacao

def test_funcao():
    """Testar a função de avaliação"""
    print("=== Testando função de avaliação ===")
    
    # Teste 1: Função simples
    try:
        result = Funcao(2, "x**2 - 4")
        print(f"f(2) = x² - 4 = {result}")
        assert abs(result - 0) < 0.001, f"Esperado 0, obtido {result}"
        print("✓ Teste 1 passou")
    except Exception as e:
        print(f"✗ Teste 1 falhou: {e}")
    
    # Teste 2: Função trigonométrica
    try:
        result = Funcao(0, "sin(x)")
        print(f"f(0) = sin(x) = {result}")
        assert abs(result - 0) < 0.001, f"Esperado 0, obtido {result}"
        print("✓ Teste 2 passou")
    except Exception as e:
        print(f"✗ Teste 2 falhou: {e}")

def test_buscar_raizes():
    """Testar busca de raízes"""
    print("\n=== Testando busca de raízes ===")
    
    try:
        raizes = buscar_raizes(-5, 5, 0.01, "x**2 - 4")
        print(f"Raízes de x² - 4 no intervalo [-5, 5]: {raizes}")
        
        # Verificar se encontrou as raízes esperadas
        raizes_numericas = [float(r) for r in raizes if r != "Nenhuma raiz encontrada no intervalo especificado"]
        assert len(raizes_numericas) >= 2, f"Esperado pelo menos 2 raízes, encontrado {len(raizes_numericas)}"
        
        # Verificar se as raízes estão próximas de ±2
        raiz_2 = any(abs(r - 2) < 0.1 for r in raizes_numericas)
        raiz_menos_2 = any(abs(r + 2) < 0.1 for r in raizes_numericas)
        
        assert raiz_2, "Raiz x = 2 não encontrada"
        assert raiz_menos_2, "Raiz x = -2 não encontrada"
        
        print("✓ Teste de busca de raízes passou")
        return raizes
    except Exception as e:
        print(f"✗ Teste de busca de raízes falhou: {e}")
        return []

def test_gerar_animacao():
    """Testar geração de animação"""
    print("\n=== Testando geração de animação ===")
    
    try:
        raizes = ["2.0", "-2.0"]
        output_path = gerar_animacao("x**2 - 4", raizes, "-5", "5", "0.01")
        print(f"Caminho da animação: {output_path}")
        
        if output_path:
            print("✓ Animação gerada com sucesso")
        else:
            print("⚠ Animação não foi gerada (pode ser normal se Manim não estiver instalado)")
            
    except Exception as e:
        print(f"✗ Teste de animação falhou: {e}")

def main():
    """Função principal"""
    print("Iniciando testes da aplicação...\n")
    
    test_funcao()
    raizes = test_buscar_raizes()
    test_gerar_animacao()
    
    print("\n=== Resumo dos testes ===")
    print("Se todos os testes passaram, a aplicação está funcionando corretamente.")
    print("Acesse http://localhost:8001/calcula para testar a interface web.")

if __name__ == "__main__":
    main() 