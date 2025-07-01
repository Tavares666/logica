from manim import *
import numpy as np
import json
import cmath
import os

class VisualizarRaizesManim(Scene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        # Configurações básicas
        self.camera.background_color = "#ffffff"
        
        try:
            # Carregar parâmetros
            json_path = os.path.join(os.path.dirname(__file__), "parametros.json")
            with open(json_path, 'r') as f:
                parametros = json.load(f)

            self.funcao = parametros["funcao"]
            self.raizes = parametros["raizes"]
            self.x_range = parametros["intervalos"]
            self.x_range = self.ajustar_dominios_negativos(self.funcao, self.x_range)
            self.precisao = parametros.get("precisao", "0.01")

            # Validar parâmetros
            assert isinstance(self.funcao, str), "A função deve ser uma string."
            assert isinstance(self.raizes, list), "As raízes devem estar em uma lista."
            assert isinstance(self.x_range, list) and len(self.x_range) == 2, "x_range deve conter dois valores."
        except Exception as e:
            print(f"Erro ao carregar parâmetros: {e}")
            # Valores padrão em caso de erro
            self.funcao = "x**2 - 4"
            self.raizes = ["2.0", "-2.0"]
            self.x_range = [-5, 5]
            self.precisao = "0.01"

    def ajustar_dominios_negativos(self, funcao_str, x_range):
        try:
            if any(op in funcao_str for op in ["log", "ln", "sqrt", "raiz"]):
                return [max(0.00000000001, float(x)) for x in x_range]
            return [float(x) for x in x_range]
        except ValueError:
            raise ValueError("Intervalo x_range contém valores não numéricos.")

    def create_function_dict(self):
        """Criar dicionário de funções matemáticas"""
        
        return {
        "x": lambda x: x,
        "sqrt": lambda x: np.sqrt(np.maximum(0, x)),
        "exp": np.exp,
        "pi": np.pi,
        "e": np.e,
        'sen': np.sin,
        'sin': np.sin,
        'cos': np.cos,
        'tan': np.tan,
        'asin': np.arcsin,
        'acos': np.arccos,
        'atan': np.arctan,
        'sinh': np.sinh,
        'cosh': np.cosh,
        'tanh': np.tanh,
        'asinh': np.arcsinh,
        'acosh': np.arccosh,
        'atanh': np.arctanh,
        'log': np.log10,
        'raiz': np.sqrt,
        'ln': np.log,
        '^': '**',
    }

    def safe_function(self, x):
        """Função segura para avaliação"""
        try:
            todas_fun = self.create_function_dict()
            todas_fun['x'] = x  # Adiciona o valor de x ao contexto
            result = eval(self.funcao, {"__builtins__": {}}, todas_fun)
            if np.isfinite(result):
                return result
            return np.nan
        except Exception:
            return np.nan

    def construct(self):
        # Título principal
        title = Text("Calculadora de Raízes", font_size=36, color="#2563eb")
        title.to_edge(UP, buff=0.5)
        
        # Fórmula da função
        func_label = Text(f"f(x) = {self.funcao}", font_size=24, color="#1e293b")
        func_label.next_to(title, DOWN, buff=0.3)
        
        # Animar título
        self.play(Write(title), run_time=1)
        self.play(Write(func_label), run_time=1)
        self.wait(0.5)
        
        # Criar eixos simples
        x_min, x_max = self.x_range[0], self.x_range[1]
        
        axes = Axes(
            x_range=[x_min, x_max, 1],
            y_range=[-10, 10, 2],
            axis_config={
                "color": "#64748b",
                "stroke_width": 2,
                "include_numbers": True,
            },
            x_length=8,
            y_length=6,
        )
        
        # Posicionar eixos
        axes.next_to(func_label, DOWN, buff=1)
        
        # Animar criação dos eixos
        self.play(Create(axes), run_time=1)
        self.wait(0.5)
        
        # Desenhar a função
        try:
            graph = axes.plot(
                self.safe_function,
                color="#f97316",
                stroke_width=3,
                x_range=[x_min, x_max]
            )
            
            # Animar o gráfico da função
            self.play(Create(graph), run_time=2)
            self.wait(0.5)
        except Exception as e:
            print(f"Erro ao plotar função: {e}")
            # Criar uma linha simples como fallback
            line = Line(start=axes.c2p(x_min, 0), end=axes.c2p(x_max, 0), color="#f97316", stroke_width=3)
            self.play(Create(line), run_time=1)
        
        # Criar pontos das raízes
        for i, raiz_str in enumerate(self.raizes):
            try:
                raiz = float(raiz_str)
                
                # Ponto da raiz
                dot = Dot(
                    point=axes.coords_to_point(raiz, 0),
                    color="#ef4444",
                    radius=0.1
                )
                
                # Label da raiz
                label = Text(
                    f"x = {raiz:.2f}",
                    font_size=16,
                    color="#1e293b"
                ).next_to(dot, UP, buff=0.2)
                
                # Animar raiz
                self.play(
                    FadeIn(dot),
                    run_time=0.6
                )
                self.play(
                    Write(label),
                    run_time=0.8
                )
                
                self.wait(0.3)
                
            except (ValueError, TypeError):
                continue
        
        # Informações simples
        num_raizes = len([r for r in self.raizes if r != "Valor inválido"])
        info_text = Text(
            f"Raízes encontradas: {num_raizes}",
            font_size=20,
            color="#2563eb"
        )
        info_text.to_edge(DOWN, buff=0.5)
        
        # Animar informações
        self.play(Write(info_text), run_time=1)
        
        # Pausa final
        self.wait(2)

    def calcular_y_range(self, x_min, x_max):
        """Calcular range do eixo Y baseado nos valores da função"""
        try:
            x_values = np.linspace(x_min, x_max, 1000)
            y_values = [self.safe_function(x) for x in x_values]
            y_values = [y for y in y_values if not np.isnan(y)]
            
            if y_values:
                y_min, y_max = min(y_values), max(y_values)
                margin = (y_max - y_min) * 0.2
                return [y_min - margin, y_max + margin]
            else:
                return [-5, 5]
        except:
            return [-5, 5]