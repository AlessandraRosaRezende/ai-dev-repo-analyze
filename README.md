# 🤖 AI Dev Repo Analyzer

Ferramenta baseada em Inteligência Artificial para analisar automaticamente repositórios do GitHub e gerar informações relevantes sobre o projeto.

O sistema utiliza técnicas de **Processamento de Linguagem Natural (NLP)** para interpretar a documentação (README.md) e fornecer insights úteis para desenvolvedores.

---

## 🚀 Funcionalidades

- 🔎 Análise de qualquer repositório público do GitHub  
- 💻 Detecção de linguagens de programação  
- ⚙️ Identificação de tecnologias utilizadas  
- 🧩 Classificação do tipo de projeto (API, biblioteca, app, etc.)  
- 🧠 Geração automática de resumo com IA  
- 📚 Criação de documentação automática  
- 💡 Sugestões de melhorias para README  

---

## 🧠 Tecnologias utilizadas

- Python  
- Transformers (HuggingFace)  
- Processamento de Linguagem Natural (NLP)  
- API do GitHub  
- Requests  

---

## 📂 Estrutura do projeto

```
ai-dev-repo-analyzer
│
├── main.py
├── analyzer.py
├── doc_generator.py
├── requirements.txt
└── README.md
```

## ⚙️ Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/ai-dev-repo-analyzer.git
cd ai-dev-repo-analyzer
```

### 2. Crie um ambiente virtual e ative-o

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

## 🚀 Uso

Execute o script passando a URL de um repositório do GitHub:

```bash
python main.py --repo https://github.com/usuario/repo
```

## 📌 Exemplo de saída
🔎 Analisando repositório...

📦 Projeto: flask
👤 Autor: pallets

💻 Linguagens:
- Python

⚙️ Tecnologias:
- flask

🧩 Tipo de projeto:
API ou Backend Web

🧠 Resumo:
Flask é um microframework web em Python para construção de aplicações web.

📚 Documentação automática:

# Documentação automática
Projeto: flask
Tipo do projeto: API ou Backend Web
Linguagens utilizadas: Python

## 💡 Sugestões para melhorar o README:
- Adicionar guia para contribuidores

## 🎯 Objetivo do projeto

Este projeto foi desenvolvido com o objetivo de aplicar conceitos de Inteligência Artificial para Desenvolvedores, criando uma ferramenta capaz de automatizar a análise de repositórios de software.

Ele busca facilitar o entendimento de projetos open source, especialmente para:

- desenvolvedores iniciantes
- estudantes de programação
- colaboradores de projetos open source

## 🔮 Possíveis melhorias futuras

- interface web (ex: Streamlit)
- análise de múltiplos repositórios
- geração automática de README melhorado
- suporte a outros arquivos além do README.md
- integração com pipelines de CI/CD

## 👩‍💻 Autora

Alessandra Rosa Rezende

## 📄 Licença

Este projeto está sob a licença MIT. Sinta-se livre para usar e contribuir.