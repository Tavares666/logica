from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.db.models import Q
from django.utils import timezone
from .models import *
from .forms import *
import json

def is_admin(user):
    return user.is_superuser

def home(request):
    filmes = Filme.objects.filter(ativo=True).order_by('-data_lancamento')
    return render(request, 'core/home.html', {'filmes': filmes})

def cadastro_usuario(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Conta criada com sucesso!')
            return redirect('home')
        else:
            messages.error(request, 'Erro ao criar conta. Verifique os dados.')
    else:
        form = UserCreationForm()
    
    return render(request, 'core/cadastro_usuario.html', {'form': form})

def login_usuario(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Bem-vindo, {user.username}!')
            return redirect('home')
        else:
            messages.error(request, 'Usuário ou senha incorretos.')
    
    return render(request, 'core/login_usuario.html')

def login_admin(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        
        if user is not None and user.is_superuser:
            login(request, user)
            messages.success(request, f'Bem-vindo, Administrador {user.username}!')
            return redirect('admin_dashboard')
        else:
            messages.error(request, 'Credenciais de administrador inválidas.')
    
    return render(request, 'core/login_admin.html')

def logout_view(request):
    logout(request)
    messages.info(request, 'Você foi desconectado.')
    return redirect('home')

@login_required
def detalhes_filme(request, filme_id):
    filme = get_object_or_404(Filme, id=filme_id, ativo=True)
    sessoes = Sessao.objects.filter(filme=filme, ativo=True).order_by('data_hora')
    return render(request, 'core/detalhes_filme.html', {
        'filme': filme,
        'sessoes': sessoes
    })

@login_required
def selecionar_poltrona(request, sessao_id):
    sessao = get_object_or_404(Sessao, id=sessao_id, ativo=True)
    poltronas = Poltrona.objects.filter(sessao=sessao).order_by('fileira', 'numero')
    tamanhos_pipoca = TamanhoPipoca.objects.all()
    
    if request.method == 'POST':
        poltrona_ids_str = request.POST.get('poltrona_ids')
        if not poltrona_ids_str:
            messages.error(request, 'Nenhuma poltrona selecionada.')
            return redirect('selecionar_poltrona', sessao_id=sessao_id)

        poltrona_ids = poltrona_ids_str.split(',')
        poltronas_selecionadas = Poltrona.objects.filter(id__in=poltrona_ids, sessao=sessao)

        # Verificar se todas as poltronas existem e não estão ocupadas
        if len(poltronas_selecionadas) != len(poltrona_ids) or any(p.ocupada for p in poltronas_selecionadas):
            messages.error(request, 'Uma ou mais poltronas selecionadas não estão disponíveis.')
            return redirect('selecionar_poltrona', sessao_id=sessao_id)

        # Calcular valor total
        pipoca_id = request.POST.get('tamanho_pipoca')
        pipoca = None
        valor_pipoca = 0
        if pipoca_id:
            pipoca = get_object_or_404(TamanhoPipoca, id=pipoca_id)
            valor_pipoca = pipoca.preco
        
        valor_total = (sessao.preco * len(poltronas_selecionadas)) + valor_pipoca

        # Criar pedido
        pedido = Pedido.objects.create(
            usuario=request.user,
            sessao=sessao,
            tamanho_pipoca=pipoca,
            valor_total=valor_total
        )
        pedido.poltronas.set(poltronas_selecionadas)
        
        # Marcar poltronas como ocupadas
        for poltrona in poltronas_selecionadas:
            poltrona.ocupada = True
            poltrona.reservada_por = request.user
            poltrona.save()
            
        return redirect('pagamento', pedido_id=pedido.id)
    
    return render(request, 'core/selecionar_poltrona.html', {
        'sessao': sessao,
        'poltronas': poltronas,
        'tamanhos_pipoca': tamanhos_pipoca
    })

@login_required
def pagamento(request, pedido_id):
    pedido = get_object_or_404(Pedido, id=pedido_id, usuario=request.user)
    
    if request.method == 'POST':
        metodo_pagamento = request.POST.get('metodo_pagamento')
        
        if metodo_pagamento:
            pedido.metodo_pagamento = metodo_pagamento
            pedido.pagamento_confirmado = True
            pedido.data_pagamento = timezone.now()
            pedido.status = 'confirmado'
            pedido.save()
            
            messages.success(request, f'Pagamento confirmado! Pedido #{pedido.id}')
            return redirect('meus_pedidos')
        else:
            messages.error(request, 'Selecione um método de pagamento.')
    
    return render(request, 'core/pagamento.html', {'pedido': pedido})

@login_required
def meus_pedidos(request):
    pedidos = Pedido.objects.filter(usuario=request.user).order_by('-data_pedido')
    return render(request, 'core/meus_pedidos.html', {'pedidos': pedidos})

# Views do Administrador
@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    total_filmes = Filme.objects.count()
    total_sessoes = Sessao.objects.count()
    total_pedidos = Pedido.objects.count()
    pedidos_pendentes = Pedido.objects.filter(status='pendente').count()
    
    return render(request, 'core/admin/dashboard.html', {
        'total_filmes': total_filmes,
        'total_sessoes': total_sessoes,
        'total_pedidos': total_pedidos,
        'pedidos_pendentes': pedidos_pendentes
    })

@login_required
@user_passes_test(is_admin)
def admin_filmes(request):
    filmes = Filme.objects.all().order_by('-created_at')
    return render(request, 'core/admin/filmes.html', {'filmes': filmes})

@login_required
@user_passes_test(is_admin)
def adicionar_filme(request):
    if request.method == 'POST':
        form = FilmeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Filme adicionado com sucesso!')
            return redirect('admin_filmes')
    else:
        form = FilmeForm()
    
    return render(request, 'core/admin/adicionar_filme.html', {'form': form})

@login_required
@user_passes_test(is_admin)
def editar_filme(request, filme_id):
    filme = get_object_or_404(Filme, id=filme_id)
    if request.method == 'POST':
        form = FilmeForm(request.POST, request.FILES, instance=filme)
        if form.is_valid():
            form.save()
            messages.success(request, 'Filme atualizado com sucesso!')
            return redirect('admin_filmes')
    else:
        form = FilmeForm(instance=filme)
    
    return render(request, 'core/admin/editar_filme.html', {'form': form, 'filme': filme})

@login_required
@user_passes_test(is_admin)
def excluir_filme(request, filme_id):
    filme = get_object_or_404(Filme, id=filme_id)
    if request.method == 'POST':
        filme.delete()
        messages.success(request, 'Filme excluído com sucesso!')
        return redirect('admin_filmes')
    
    return render(request, 'core/admin/excluir_filme.html', {'filme': filme})

@login_required
@user_passes_test(is_admin)
def admin_sessoes(request):
    sessoes = Sessao.objects.all().order_by('data_hora')
    return render(request, 'core/admin/sessoes.html', {'sessoes': sessoes})

@login_required
@user_passes_test(is_admin)
def adicionar_sessao(request):
    if request.method == 'POST':
        form = SessaoForm(request.POST)
        if form.is_valid():
            sessao = form.save()
            # Sempre criar 40 poltronas: 4 fileiras (A-D), 10 poltronas cada
            fileiras = ['A', 'B', 'C', 'D']
            for fileira in fileiras:
                for numero in range(1, 11):
                    Poltrona.objects.create(
                        sessao=sessao,
                        numero=str(numero).zfill(2),
                        fileira=fileira
                    )
            messages.success(request, f'Sessão para "{sessao.filme.titulo}" criada com 40 poltronas disponíveis.')
            return redirect('admin_sessoes')
    else:
        form = SessaoForm()
    return render(request, 'core/admin/adicionar_sessao.html', {'form': form})

@login_required
@user_passes_test(is_admin)
def admin_pedidos(request):
    pedidos = Pedido.objects.all().order_by('-data_pedido')
    return render(request, 'core/admin/pedidos.html', {'pedidos': pedidos})

@login_required
@user_passes_test(is_admin)
def alterar_status_pedido(request, pedido_id):
    pedido = get_object_or_404(Pedido, id=pedido_id)
    if request.method == 'POST':
        novo_status = request.POST.get('status')
        if novo_status in ['pendente', 'confirmado', 'cancelado']:
            pedido.status = novo_status
            pedido.save()
            messages.success(request, f'Status do pedido alterado para {novo_status}.')
        return redirect('admin_pedidos')
    
    return render(request, 'core/admin/alterar_status_pedido.html', {'pedido': pedido})

# API para verificar poltronas disponíveis
@csrf_exempt
def verificar_poltronas(request, sessao_id):
    if request.method == 'POST':
        data = json.loads(request.body)
        poltronas_ocupadas = Poltrona.objects.filter(
            sessao_id=sessao_id,
            ocupada=True
        ).values_list('id', flat=True)
        
        return JsonResponse({
            'poltronas_ocupadas': list(poltronas_ocupadas)
        })
    
    return JsonResponse({'error': 'Método não permitido'}, status=405)
