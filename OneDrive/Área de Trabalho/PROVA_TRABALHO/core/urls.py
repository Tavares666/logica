from django.urls import path
from . import views

urlpatterns = [
    # Páginas principais
    path('', views.home, name='home'),
    
    # Autenticação
    path('cadastro/', views.cadastro_usuario, name='cadastro_usuario'),
    path('login/', views.login_usuario, name='login_usuario'),
    path('login/admin/', views.login_admin, name='login_admin'),
    path('logout/', views.logout_view, name='logout'),
    
    # Funcionalidades do usuário
    path('filme/<int:filme_id>/', views.detalhes_filme, name='detalhes_filme'),
    path('sessao/<int:sessao_id>/poltronas/', views.selecionar_poltrona, name='selecionar_poltrona'),
    path('pagamento/<int:pedido_id>/', views.pagamento, name='pagamento'),
    path('meus-pedidos/', views.meus_pedidos, name='meus_pedidos'),
    
    # Área do Administrador
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('dashboard/filmes/', views.admin_filmes, name='admin_filmes'),
    path('dashboard/filmes/adicionar/', views.adicionar_filme, name='adicionar_filme'),
    path('dashboard/filmes/<int:filme_id>/editar/', views.editar_filme, name='editar_filme'),
    path('dashboard/filmes/<int:filme_id>/excluir/', views.excluir_filme, name='excluir_filme'),
    path('dashboard/sessoes/', views.admin_sessoes, name='admin_sessoes'),
    path('dashboard/sessoes/adicionar/', views.adicionar_sessao, name='adicionar_sessao'),
    path('dashboard/pedidos/', views.admin_pedidos, name='admin_pedidos'),
    path('dashboard/pedidos/<int:pedido_id>/status/', views.alterar_status_pedido, name='alterar_status_pedido'),
    
    # API
    path('api/verificar-poltronas/<int:sessao_id>/', views.verificar_poltronas, name='verificar_poltronas'),
] 