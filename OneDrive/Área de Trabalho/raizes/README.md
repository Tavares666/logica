# Calculadora de Raízes - Teorema do Valor Intermediário

Uma aplicação web moderna para calcular raízes de funções matemáticas usando o Teorema do Valor Intermediário, desenvolvida em Django.

## 🎨 Design

- **Cores**: Azul como cor primária, fundo branco e detalhes laranjas
- **Interface**: Minimalista e responsiva
- **UX**: Foco na simplicidade e usabilidade

## ✨ Funcionalidades

### 🧮 Calculadora de Raízes
- Suporte completo a funções matemáticas:
  - Polinômios: `x² - 4`, `x³ - 2x + 1`
  - Trigonométricas: `sin(x)`, `cos(x) - 0.5`, `tan(x)`
  - Exponenciais: `e^x - 2`, `2^x - 8`
  - Logarítmicas: `ln(x) - 1`, `log(x) - 2`
  - E muito mais!

### 🔍 Algoritmo Inteligente
- Busca automática de todas as raízes no intervalo especificado
- Método da bissecção otimizado
- Três níveis de precisão: Baixa (0.1), Média (0.01), Alta (0.001)

### 📱 Interface Responsiva
- Design adaptável para desktop, tablet e mobile
- Animações suaves e feedback visual
- Notificações em tempo real

## 🚀 Como Usar

### 1. Acesse a Aplicação
```bash
python manage.py runserver 8001
```
Acesse: http://localhost:8001

### 2. Digite sua Função
- Use `x` como variável
- Exemplos: `x**2 - 4`, `sin(x)`, `e**x - 2`

### 3. Defina o Intervalo
- Escolha onde procurar as raízes
- Exemplo: -10 a 10

### 4. Escolha a Precisão
- Baixa: 0.1 (rápido)
- Média: 0.01 (padrão)
- Alta: 0.001 (preciso)

### 5. Calcule
- Clique em "Calcular Raízes"
- Veja os resultados instantaneamente

## 🛠️ Instalação

### Pré-requisitos
- Python 3.8+
- pip

### Passos
1. Clone o repositório
```bash
git clone <url-do-repositorio>
cd raizes
```

2. Instale as dependências
```bash
pip install -r requirements.txt
```

3. Execute as migrações
```bash
python manage.py migrate
```

4. Inicie o servidor
```bash
python manage.py runserver 8001
```

5. Acesse http://localhost:8001

## 📁 Estrutura do Projeto

```
raizes/
├── raizes/                 # Configurações do Django
├── raizes_app/            # Aplicação principal
│   ├── templates/         # Templates HTML
│   ├── static/           # Arquivos estáticos (CSS, JS)
│   ├── views.py          # Lógica da aplicação
│   └── models.py         # Modelos de dados
├── media/                # Arquivos de mídia
├── manage.py             # Script de gerenciamento
└── requirements.txt      # Dependências
```

## 🎯 Páginas

### Página Inicial (`/`)
- Apresentação do projeto
- Recursos principais
- Como usar
- Call-to-action

### Calculadora (`/home`)
- Formulário de entrada
- Resultados em tempo real
- Interface limpa e focada

## 🔧 Tecnologias

- **Backend**: Django 4.2+
- **Frontend**: HTML5, CSS3, JavaScript
- **Matemática**: NumPy, Math
- **Design**: CSS Custom Properties, Flexbox, Grid

## 🎨 Paleta de Cores

- **Primária**: Azul (#2563eb)
- **Fundo**: Branco (#ffffff)
- **Detalhes**: Laranja (#f97316)
- **Texto**: Cinza escuro (#1e293b)

## 📱 Responsividade

- **Desktop**: Layout em grid de 2 colunas
- **Tablet**: Layout adaptativo
- **Mobile**: Layout em coluna única

## 🔍 Funcionalidades Matemáticas

### Funções Suportadas
- **Aritméticas**: `+`, `-`, `*`, `/`, `**`
- **Trigonométricas**: `sin`, `cos`, `tan`, `sec`, `csc`, `cot`
- **Inversas**: `asin`, `acos`, `atan`, `arcsin`, `arccos`, `arctan`
- **Hiperbólicas**: `sinh`, `cosh`, `tanh`
- **Logarítmicas**: `log`, `ln`, `log2`
- **Exponenciais**: `exp`, `e`
- **Raízes**: `sqrt`, `cbrt`
- **Constantes**: `pi`, `e`

### Exemplos de Uso
```python
# Polinômios
x**2 - 4          # Raízes: -2, 2
x**3 - 2*x + 1    # Raiz cúbica
2*x**2 + 3*x - 5  # Equação quadrática

# Trigonométricas
sin(x)            # Seno
cos(x) - 0.5      # Cosseno
tan(x) - 1        # Tangente

# Exponenciais
e**x - 2          # Exponencial natural
2**x - 8          # Exponencial base 2

# Logarítmicas
ln(x) - 1         # Logaritmo natural
log(x) - 2        # Logaritmo base 10
```

## 🚀 Melhorias Recentes

- ✅ Design azul com detalhes laranjas
- ✅ Página inicial simplificada
- ✅ Remoção de exemplos de funções
- ✅ Interface mais limpa e focada
- ✅ Melhor tratamento de erros
- ✅ Notificações em tempo real

## 📞 Suporte

Para dúvidas ou problemas:
1. Verifique se todas as dependências estão instaladas
2. Certifique-se de que o Python 3.8+ está instalado
3. Verifique se a porta 8001 está disponível

## 📄 Licença

Este projeto é de uso educacional e acadêmico. 