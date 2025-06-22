# 🎬 Sistema de Cinema Django

Um sistema completo de gerenciamento de cinema desenvolvido em Django, com funcionalidades para usuários e administradores.

## ✨ Funcionalidades

### 👥 Para Usuários
- ✅ Cadastro e login de usuários
- ✅ Visualização de filmes em cartaz
- ✅ Assistir trailers dos filmes
- ✅ Seleção de poltronas
- ✅ Escolha de tamanho de pipoca
- ✅ Histórico de pedidos
- ✅ Interface responsiva e moderna

### 👨‍💼 Para Administradores
- ✅ Login administrativo
- ✅ Dashboard com estatísticas
- ✅ Gerenciamento completo de filmes (adicionar, editar, excluir)
- ✅ Upload de cartazes e trailers
- ✅ Gerenciamento de sessões
- ✅ Controle de pedidos
- ✅ Painel administrativo personalizado

## 🚀 Instalação

### Pré-requisitos
- Python 3.8+
- pip

### Passos para instalação

1. **Clone ou baixe o projeto**
```bash
# Se estiver usando git
git clone <url-do-repositorio>
cd PROVA_TRABALHO
```

2. **Crie um ambiente virtual**
```bash
python -m venv venv
```

3. **Ative o ambiente virtual**
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. **Instale as dependências**
```bash
pip install django pillow
```

5. **Execute as migrações**
```bash
python manage.py migrate
```

6. **Popule o banco de dados com dados de exemplo**
```bash
python populate_db.py
```

7. **Inicie o servidor**
```bash
python manage.py runserver
```

8. **Acesse o sistema**
- 🌐 **Site principal**: http://localhost:8000
- 🔧 **Admin Django**: http://localhost:8000/admin

## 📋 Credenciais de Acesso

### Administrador
- **Usuário**: `admin`
- **Senha**: `admin123`

### Usuário de Teste
- Crie uma conta através do formulário de cadastro no site

## 🎯 Como Usar

### Para Usuários
1. Acesse http://localhost:8000
2. Clique em "Cadastrar" para criar uma conta
3. Faça login com suas credenciais
4. Navegue pelos filmes em cartaz
5. Clique em "Ver Detalhes" para ver mais informações
6. Escolha uma sessão e clique em "Reservar"
7. Selecione sua poltrona e tamanho de pipoca
8. Confirme a reserva

### Para Administradores
1. Acesse http://localhost:8000/login-admin/
2. Faça login com as credenciais de administrador
3. Use o dashboard para gerenciar o sistema
4. Adicione, edite ou remova filmes
5. Gerencie sessões e pedidos

## 🏗️ Estrutura do Projeto

```
PROVA_TRABALHO/
├── cinema/                 # Configurações do projeto
│   ├── settings.py        # Configurações do Django
│   ├── urls.py           # URLs principais
│   └── wsgi.py           # Configuração WSGI
├── core/                  # Aplicação principal
│   ├── models.py         # Modelos de dados
│   ├── views.py          # Lógica de negócio
│   ├── forms.py          # Formulários
│   ├── admin.py          # Configuração do admin
│   └── urls.py           # URLs da aplicação
├── templates/            # Templates HTML
│   ├── base.html         # Template base
│   └── core/             # Templates da aplicação
├── static/               # Arquivos estáticos
├── media/                # Uploads de mídia
├── populate_db.py        # Script para popular dados
├── manage.py             # Script de gerenciamento Django
└── README.md             # Este arquivo
```

## 📊 Modelos de Dados

- **Filme**: Informações dos filmes (título, descrição, cartaz, trailer)
- **Sala**: Salas de cinema
- **Sessao**: Sessões de filmes
- **Poltrona**: Poltronas das salas
- **TamanhoPipoca**: Opções de pipoca
- **Pedido**: Reservas dos usuários

## 🎨 Tecnologias Utilizadas

- **Backend**: Django 4.2+
- **Frontend**: Bootstrap 5, Font Awesome
- **Banco de Dados**: SQLite (padrão)
- **Upload de Imagens**: Pillow

## 🔧 Personalização

### Adicionar Novos Filmes
1. Faça login como administrador
2. Acesse "Gerenciar Filmes"
3. Clique em "Adicionar Filme"
4. Preencha as informações e faça upload do cartaz
5. Adicione a URL do trailer (YouTube)

### Configurar Salas
1. Acesse o admin Django (/admin)
2. Vá em "Salas"
3. Adicione novas salas com suas capacidades

### Gerenciar Sessões
1. Acesse "Gerenciar Sessões"
2. Crie novas sessões vinculando filmes e salas
3. Defina horários e preços

## 🐛 Solução de Problemas

### Erro de migração
```bash
python manage.py makemigrations
python manage.py migrate
```

### Erro de dependências
```bash
pip install -r requirements.txt
```

### Erro de mídia
Certifique-se de que a pasta `media/` existe:
```bash
mkdir media
```

## 📝 Licença

Este projeto foi desenvolvido para fins educacionais.

## 🤝 Contribuição

Para contribuir com o projeto:
1. Faça um fork do repositório
2. Crie uma branch para sua feature
3. Commit suas mudanças
4. Push para a branch
5. Abra um Pull Request

---

**Desenvolvido com ❤️ usando Django** 