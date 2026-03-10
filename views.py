from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Usuario1
from .models import Livro
from .models import Curso1



def home(request):
    return render(request, 'home.html')

def cadastro(request):
   if request.method=='GET':
       usuario=Usuario1.objects.all()
       return render(request, 'cadastro.html', {'usuario':usuario})
   else:
       nome1=request.POST.get('nome') #get no campo do formulário
       idade1=request.POST.get('idade')
       email1=request.POST.get('email')
       user=Usuario1(
           nome=nome1,
           idade=idade1,
           email=email1,
       )
       user.save()#salvando no banco
       return redirect('cadastro') #exibindo o nome na tela

def cadastrarLivro(request):
   if request.method=='GET':
       livros=Livro.objects.all()
       return render(request, 'livro.html', {'livros': livros})
   else:
       titulo1=request.POST.get('titulo')
       autor1=request.POST.get('autor')
       preco1=request.POST.get('preco')
       livro=Livro(
           titulo=titulo1,
           autor=autor1,
           preco=preco1,
       )
       livro.save()
       return redirect("livro")


def cadastrarCurso(request):
   if request.method=='GET':
       curso=Curso1.objects.all()
       return render(request, 'curso.html', {'curso': curso})
   else:
       curso1=request.POST.get('curso')
       coordenador1=request.POST.get('coordenador')
       tempo1=request.POST.get('tempo')
       curso=Curso1(
           curso=curso1,
           coordenador=coordenador1,
           tempo=tempo1,
       )
       curso.save()
       return redirect("curso")



