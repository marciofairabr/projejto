# 🎯 Projeto Django - Cadastro de Pessoa com Validação e Deploy Automatizado

Este projeto é um sistema Django com PostgreSQL, contendo:

- Validação de CPF, e-mail e telefone
- Interface com formulário HTML
- Banco de dados PostgreSQL com Docker
- Suporte a múltiplos ambientes (dev, homolog, prod)
- Deploy automatizado com GitHub Actions

---

## ⚙️ Estrutura de Ambientes

| Ambiente     | Branch Git        | Arquivo settings           |
|--------------|-------------------|----------------------------|
| Desenvolvimento | `develop`         | `cpf_project.settings.dev` |
| Homologação  | `homolog`         | `cpf_project.settings.homolog` |
| Produção     | `main`            | `cpf_project.settings.prod` |

---

## 🚀 Como rodar localmente com Docker

```bash
docker-compose build
docker-compose run web python manage.py migrate
docker-compose up