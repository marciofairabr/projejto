from django.test import TestCase
from .forms import PessoaForm
from .models import Pessoa

class PessoaFormTest(TestCase):

    def test_cpf_valido(self):
        """CPF válido deve passar"""
        data = {
            'nome': 'João da Silva',
            'cpf': '12345678909',  # CPF válido de teste
            'email': 'joao@teste.com',
            'telefone': '(11)912345678'
        }
        form = PessoaForm(data=data)
        self.assertTrue(form.is_valid())

    def test_cpf_invalido(self):
        """CPF inválido deve falhar"""
        data = {
            'nome': 'Maria',
            'cpf': '12345678900',  # CPF inválido
            'email': 'maria@teste.com',
            'telefone': '11912345678'
        }
        form = PessoaForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('cpf', form.errors)

    def test_email_invalido(self):
        """E-mail inválido deve falhar"""
        data = {
            'nome': 'Carlos',
            'cpf': '12345678909',
            'email': 'email-invalido',  # inválido
            'telefone': '(11)912345678'
        }
        form = PessoaForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('email', form.errors)

    def test_telefone_invalido(self):
        """Telefone inválido deve falhar"""
        data = {
            'nome': 'Ana',
            'cpf': '12345678909',
            'email': 'ana@teste.com',
            'telefone': '123'  # muito curto
        }
        form = PessoaForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('telefone', form.errors)

    def test_cpf_repetido(self):
        """Não deve permitir dois CPFs iguais"""
        Pessoa.objects.create(
            nome='João', 
            cpf='12345678909', 
            email='joao@teste.com', 
            telefone='11912345678'
        )
        data = {
            'nome': 'Clone',
            'cpf': '12345678909',
            'email': 'clone@teste.com',
            'telefone': '11912345678'
        }
        form = PessoaForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('cpf', form.errors)