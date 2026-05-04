# 📚 Gerenciador de Notas Escolares

Script em Python para calcular a média bimestral de alunos e determinar sua situação final (Aprovado, Recuperação ou Reprovado).

---

## 🚀 Funcionalidades

- Entrada do nome do aluno e das 4 notas bimestrais
- Cálculo automático da média aritmética simples
- Classificação da situação final do aluno
- Relatório formatado exibido no terminal
- Tratamento de erros para entradas inválidas

---

## 🗂️ Estrutura do Projeto

```
gerenciador-notas/
│
├── gerenciador_notas.py   # Script principal
└── README.md              # Este arquivo
```

---

## ▶️ Como executar

**Pré-requisito:** Python 3.8 ou superior instalado.

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/gerenciador-notas.git

# Acesse a pasta
cd gerenciador-notas

# Execute o script
python gerenciador_notas.py
```

---

## 📋 Exemplo de uso

```
=============================================
    SISTEMA DE GERENCIAMENTO DE NOTAS
=============================================

Digite o nome do aluno: Maria Souza

Digite as 4 notas bimestrais de Maria Souza:
  Nota do 1º bimestre (0 a 10): 8.0
  Nota do 2º bimestre (0 a 10): 7.5
  Nota do 3º bimestre (0 a 10): 6.0
  Nota do 4º bimestre (0 a 10): 9.0

=============================================
       RELATÓRIO DE DESEMPENHO ESCOLAR
=============================================
  Aluno   : Maria Souza
---------------------------------------------
  1º Bimestre: 8.00
  2º Bimestre: 7.50
  3º Bimestre: 6.00
  4º Bimestre: 9.00
---------------------------------------------
  Média Final : 7.62
  Situação    : ✅ Aprovado
=============================================
```

---

## 📐 Critérios de avaliação

| Média        | Situação      |
|-------------|---------------|
| >= 7.0      | ✅ Aprovado    |
| 5.0 a 6.9   | ⚠️ Recuperação |
| < 5.0       | ❌ Reprovado   |

---

## 🛠️ Tecnologias

- **Linguagem:** Python 3
- **Bibliotecas:** Apenas a biblioteca padrão (sem dependências externas)

---

## 👤 Autor

Feito por **Henrique Brandão** — [github.com/seu-usuario]((https://github.com/riqueikki))

---

## 📄 Licença

Este projeto está sob a licença pelo Pedagogo e Dev Henrique Brandão. Sinta-se livre para usar e modificar.
