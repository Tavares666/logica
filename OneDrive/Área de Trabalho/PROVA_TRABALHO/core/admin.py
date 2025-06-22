from django.contrib import admin
from .models import Filme, Sala, Sessao, Poltrona, TamanhoPipoca, Pedido

@admin.register(Filme)
class FilmeAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'genero', 'duracao', 'data_lancamento', 'ativo']
    list_filter = ['genero', 'ativo', 'data_lancamento']
    search_fields = ['titulo', 'descricao']
    list_editable = ['ativo']

@admin.register(Sala)
class SalaAdmin(admin.ModelAdmin):
    list_display = ['nome', 'capacidade', 'ativo']
    list_filter = ['ativo']
    list_editable = ['ativo']

@admin.register(Sessao)
class SessaoAdmin(admin.ModelAdmin):
    list_display = ['filme', 'sala', 'data_hora', 'preco', 'ativo']
    list_filter = ['ativo', 'data_hora', 'sala']
    search_fields = ['filme__titulo']
    list_editable = ['ativo', 'preco']

@admin.register(Poltrona)
class PoltronaAdmin(admin.ModelAdmin):
    list_display = ['sessao', 'numero', 'fileira', 'ocupada', 'reservada_por']
    list_filter = ['ocupada', 'sessao__filme', 'sessao__sala']
    search_fields = ['sessao__filme__titulo', 'numero', 'fileira']

@admin.register(TamanhoPipoca)
class TamanhoPipocaAdmin(admin.ModelAdmin):
    list_display = ['nome', 'preco', 'descricao']
    list_editable = ['preco']

@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'usuario', 'sessao', 'valor_total', 'status', 'pagamento_confirmado', 'data_pedido')
    list_filter = ('status', 'metodo_pagamento', 'pagamento_confirmado', 'data_pedido', 'sessao__filme')
    search_fields = ('usuario__username', 'sessao__filme__titulo')
    list_editable = ('status', 'pagamento_confirmado')
    readonly_fields = ('data_pedido', 'data_pagamento', 'valor_total')
    
    fieldsets = (
        ('Informações Básicas', {
            'fields': ('usuario', 'sessao', 'poltronas', 'tamanho_pipoca', 'valor_total')
        }),
        ('Status e Pagamento', {
            'fields': ('status', 'metodo_pagamento', 'pagamento_confirmado')
        }),
        ('Datas', {
            'fields': ('data_pedido', 'data_pagamento'),
            'classes': ('collapse',)
        }),
    )
    filter_horizontal = ('poltronas',)
