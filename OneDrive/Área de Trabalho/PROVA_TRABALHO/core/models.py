from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

class Filme(models.Model):
    titulo = models.CharField(max_length=200)
    descricao = models.TextField()
    duracao = models.IntegerField(help_text="Duração em minutos")
    genero = models.CharField(max_length=100)
    cartaz = models.ImageField(upload_to='cartazes/', null=True, blank=True)
    trailer_url = models.URLField(blank=True, null=True)
    data_lancamento = models.DateField()
    ativo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.titulo

    class Meta:
        verbose_name = "Filme"
        verbose_name_plural = "Filmes"

class Sala(models.Model):
    nome = models.CharField(max_length=50)
    capacidade = models.IntegerField()
    ativo = models.BooleanField(default=True)

    def __str__(self):
        return f"Sala {self.nome}"

    class Meta:
        verbose_name = "Sala"
        verbose_name_plural = "Salas"

class Sessao(models.Model):
    filme = models.ForeignKey(Filme, on_delete=models.CASCADE)
    sala = models.ForeignKey(Sala, on_delete=models.CASCADE)
    data_hora = models.DateTimeField()
    preco = models.DecimalField(max_digits=8, decimal_places=2)
    ativo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.filme.titulo} - {self.sala.nome} - {self.data_hora.strftime('%d/%m/%Y %H:%M')}"

    class Meta:
        verbose_name = "Sessão"
        verbose_name_plural = "Sessões"

class Poltrona(models.Model):
    sessao = models.ForeignKey(Sessao, on_delete=models.CASCADE)
    numero = models.CharField(max_length=10)
    fileira = models.CharField(max_length=5)
    ocupada = models.BooleanField(default=False)
    reservada_por = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"Sessão {self.sessao.id} - {self.fileira}{self.numero}"

    class Meta:
        verbose_name = "Poltrona"
        verbose_name_plural = "Poltronas"
        unique_together = ['sessao', 'numero', 'fileira']

class TamanhoPipoca(models.Model):
    nome = models.CharField(max_length=50)
    preco = models.DecimalField(max_digits=6, decimal_places=2)
    descricao = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.nome} - R$ {self.preco}"

    class Meta:
        verbose_name = "Tamanho de Pipoca"
        verbose_name_plural = "Tamanhos de Pipoca"

class Pedido(models.Model):
    STATUS_CHOICES = [
        ('pendente', 'Pendente'),
        ('confirmado', 'Confirmado'),
        ('cancelado', 'Cancelado'),
    ]
    
    METODO_PAGAMENTO_CHOICES = [
        ('cartao_credito', 'Cartão de Crédito'),
        ('cartao_debito', 'Cartão de Débito'),
        ('pix', 'PIX'),
        ('dinheiro', 'Dinheiro'),
    ]

    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    sessao = models.ForeignKey(Sessao, on_delete=models.CASCADE)
    poltronas = models.ManyToManyField(Poltrona)
    tamanho_pipoca = models.ForeignKey(TamanhoPipoca, on_delete=models.CASCADE, null=True, blank=True)
    valor_total = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pendente')
    metodo_pagamento = models.CharField(max_length=20, choices=METODO_PAGAMENTO_CHOICES, null=True, blank=True)
    pagamento_confirmado = models.BooleanField(default=False)
    data_pedido = models.DateTimeField(auto_now_add=True)
    data_pagamento = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"Pedido {self.id} - {self.usuario.username} - {self.sessao}"

    class Meta:
        verbose_name = "Pedido"
        verbose_name_plural = "Pedidos"
