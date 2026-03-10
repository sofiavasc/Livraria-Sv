from django.db import models
class Usuario1(models.Model):
   nome= models.CharField(max_length=50)
   idade=models.IntegerField()
   email=models.CharField(max_length=50)

class Livro(models.Model):
   titulo=models.CharField(max_length=50)
   autor=models.CharField(max_length=50)
   preco=models.CharField(max_length=50)

class Curso1(models.Model):
   curso=models.CharField(max_length=50)
   coordenador=models.CharField(max_length=50)
   tempo=models.CharField(max_length=50)