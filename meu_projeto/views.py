from django.shortcuts import render, redirect
from .models import Produto

def criar_produto(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        preco = request.POST.get('preco')
        quantidade = request.POST.get('quantidade')

        Produto.objects.create(
            nome=nome,
            preco=preco,
            quantidade=quantidade
        )
        return redirect('listar_produtos')

    return render(request, 'criar.html')

    def listar_produtos(request):
    produtos = Produto.objects.all()
    return render(request, 'listar.html', {'produtos': produtos})

    def buscar_produto(request):
    query = request.GET.get('q')
    produtos = Produto.objects.filter(nome__icontains=query)
    return render(request, 'listar.html', {'produtos': produtos})

    def editar_produto(request, id):
    produto = Produto.objects.get(id=id)

    if request.method == 'POST':
        produto.nome = request.POST.get('nome')
        produto.preco = request.POST.get('preco')
        produto.quantidade = request.POST.get('quantidade')
        produto.save()
        return redirect('listar_produtos')

    return render(request, 'editar.html', {'produto': produto})

    def deletar_produto(request, id):
    produto = Produto.objects.get(id=id)
    produto.delete()
    return redirect('listar_produtos')

