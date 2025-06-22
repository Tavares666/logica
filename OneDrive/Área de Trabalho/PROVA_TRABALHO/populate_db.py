#!/usr/bin/env python
import os
import django
from datetime import datetime, timedelta
from django.utils import timezone

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cinema.settings')
django.setup()

from django.contrib.auth.models import User
from core.models import Filme, Sala, Sessao, Poltrona, TamanhoPipoca, Pedido

def create_superuser():
    """Criar usuário administrador"""
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@cinema.com', 'admin123')
        print("✅ Usuário administrador criado: admin/admin123")

def create_sample_data():
    """Criar dados de exemplo"""
    
    # Criar tamanhos de pipoca
    pipocas = [
        {'nome': 'Pequena', 'preco': 8.00, 'descricao': 'Pipoca pequena com 300ml'},
        {'nome': 'Média', 'preco': 12.00, 'descricao': 'Pipoca média com 500ml'},
        {'nome': 'Grande', 'preco': 16.00, 'descricao': 'Pipoca grande com 700ml'},
        {'nome': 'Família', 'preco': 25.00, 'descricao': 'Pipoca família com 1L'},
    ]
    
    for pipoca_data in pipocas:
        pipoca, created = TamanhoPipoca.objects.get_or_create(
            nome=pipoca_data['nome'],
            defaults=pipoca_data
        )
        if created:
            print(f"✅ Pipoca {pipoca.nome} criada")
    
    # Criar salas
    salas = [
        {'nome': 'Sala 1', 'capacidade': 50},
        {'nome': 'Sala 2', 'capacidade': 80},
        {'nome': 'Sala 3', 'capacidade': 120},
    ]
    
    for sala_data in salas:
        sala, created = Sala.objects.get_or_create(
            nome=sala_data['nome'],
            defaults=sala_data
        )
        if created:
            print(f"✅ Sala {sala.nome} criada")
    
    # Criar filmes
    filmes = [
        {
            'titulo': 'Vingadores: Ultimato',
            'descricao': 'Após os eventos devastadores de "Vingadores: Guerra Infinita", o universo está em ruínas. Com a ajuda dos aliados restantes, os Vingadores se reúnem mais uma vez para reverter as ações de Thanos e restaurar o equilíbrio do universo.',
            'duracao': 181,
            'genero': 'Ação/Aventura',
            'data_lancamento': datetime.now().date() - timedelta(days=30),
            'trailer_url': 'https://www.youtube.com/embed/TcMBFSGVi1c'
        },
        {
            'titulo': 'Interestelar',
            'descricao': 'Uma equipe de exploradores viaja através de um buraco de minhoca no espaço na tentativa de garantir a sobrevivência da humanidade.',
            'duracao': 169,
            'genero': 'Ficção Científica',
            'data_lancamento': datetime.now().date() - timedelta(days=15),
            'trailer_url': 'https://www.youtube.com/embed/2LqzF5WauAw'
        },
        {
            'titulo': 'O Rei Leão',
            'descricao': 'Simba, um jovem leão, deve aceitar seu destino como rei após a morte de seu pai, mas primeiro precisa aprender a lidar com a responsabilidade.',
            'duracao': 118,
            'genero': 'Animação/Aventura',
            'data_lancamento': datetime.now().date() - timedelta(days=7),
            'trailer_url': 'https://www.youtube.com/embed/7TavVZMewpY'
        },
        {
            'titulo': 'Joker',
            'descricao': 'Em Gotham City, Arthur Fleck, um comediante fracassado, é ignorado e maltratado pela sociedade. Ele então embarca em uma espiral descendente de revolução e crime sangrento.',
            'duracao': 122,
            'genero': 'Drama/Thriller',
            'data_lancamento': datetime.now().date() - timedelta(days=3),
            'trailer_url': 'https://www.youtube.com/embed/zAGVQLHvwOY'
        }
    ]
    
    for filme_data in filmes:
        filme, created = Filme.objects.get_or_create(
            titulo=filme_data['titulo'],
            defaults=filme_data
        )
        if created:
            print(f"✅ Filme {filme.titulo} criado")
    
    # Criar sessões
    sessoes_data = [
        {
            'filme': 'Vingadores: Ultimato',
            'sala': 'Sala 1',
            'data_hora': datetime.now() + timedelta(days=1, hours=14),
            'preco': 25.00
        },
        {
            'filme': 'Vingadores: Ultimato',
            'sala': 'Sala 2',
            'data_hora': datetime.now() + timedelta(days=1, hours=20),
            'preco': 30.00
        },
        {
            'filme': 'Interestelar',
            'sala': 'Sala 3',
            'data_hora': datetime.now() + timedelta(days=2, hours=15),
            'preco': 28.00
        },
        {
            'filme': 'O Rei Leão',
            'sala': 'Sala 1',
            'data_hora': datetime.now() + timedelta(days=1, hours=16),
            'preco': 22.00
        },
        {
            'filme': 'Joker',
            'sala': 'Sala 2',
            'data_hora': datetime.now() + timedelta(days=2, hours=21),
            'preco': 26.00
        }
    ]
    
    for sessao_data in sessoes_data:
        filme = Filme.objects.get(titulo=sessao_data['filme'])
        sala = Sala.objects.get(nome=sessao_data['sala'])
        
        sessao, created = Sessao.objects.get_or_create(
            filme=filme,
            sala=sala,
            data_hora=sessao_data['data_hora'],
            defaults={'preco': sessao_data['preco']}
        )
        
        if created:
            print(f"✅ Sessão criada: {filme.titulo} - {sala.nome} - {sessao_data['data_hora'].strftime('%d/%m/%Y %H:%M')}")
            
            # Criar poltronas para esta sessão
            fileiras = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
            for fileira in fileiras:
                for numero in range(1, 11):  # 10 poltronas por fileira
                    Poltrona.objects.create(
                        sessao=sessao,
                        numero=str(numero).zfill(2),
                        fileira=fileira
                    )

def create_sample_orders():
    """Criar pedidos de exemplo"""
    user, created = User.objects.get_or_create(
        username='teste',
        defaults={'email': 'teste@cinema.com', 'first_name': 'Usuário', 'last_name': 'Teste'}
    )
    if created:
        user.set_password('teste123')
        user.save()
        print("✅ Usuário de teste criado: teste/teste123")
    
    sessoes = Sessao.objects.all()[:2]
    pipocas = TamanhoPipoca.objects.all()
    
    for i, sessao in enumerate(sessoes):
        poltronas_disponiveis = list(Poltrona.objects.filter(sessao=sessao, ocupada=False)[:2])
        
        if len(poltronas_disponiveis) == 2:
            pipoca = pipocas[i % len(pipocas)] if pipocas else None
            
            valor_total = (sessao.preco * len(poltronas_disponiveis)) + (pipoca.preco if pipoca else 0)
            
            pedido = Pedido.objects.create(
                usuario=user,
                sessao=sessao,
                tamanho_pipoca=pipoca,
                valor_total=valor_total,
                status='confirmado',
                metodo_pagamento='cartao_credito',
                pagamento_confirmado=True,
                data_pagamento=timezone.now()
            )
            pedido.poltronas.set(poltronas_disponiveis)
            
            for poltrona in poltronas_disponiveis:
                poltrona.ocupada = True
                poltrona.reservada_por = user
                poltrona.save()
            
            print(f"✅ Pedido de exemplo criado: #{pedido.id} com {len(poltronas_disponiveis)} poltronas")

if __name__ == '__main__':
    print("🚀 Populando banco de dados...")
    create_superuser()
    create_sample_data()
    create_sample_orders()
    print("✅ Banco de dados populado com sucesso!")
    print("\n📋 Credenciais de acesso:")
    print("👤 Administrador: admin/admin123")
    print("👤 Usuário de teste: teste/teste123")
    print("\n🌐 Acesse: http://localhost:8000") 