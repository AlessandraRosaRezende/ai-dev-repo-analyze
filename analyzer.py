import requests
from transformers import pipeline

summarizer = pipeline("text-generation", model="distilgpt2")

def extract_repo_info(url):
    parts = url.strip().split("/")
    return parts[3], parts[4]


def download_readme(user, repo):

    urls = [
        f"https://raw.githubusercontent.com/{user}/{repo}/main/README.md",
        f"https://raw.githubusercontent.com/{user}/{repo}/master/README.md"
    ]

    for url in urls:
        r = requests.get(url)
        if r.status_code == 200:
            return r.text

    return None


def get_languages(user, repo):

    url = f"https://api.github.com/repos/{user}/{repo}/languages"
    r = requests.get(url)

    if r.status_code == 200:
        return list(r.json().keys())

    return []


def detect_technologies(readme):

    keywords = [
        "react", "node", "flask", "django", "spring",
        "docker", "kubernetes", "tensorflow",
        "pytorch", "android", "kotlin", "sql"
    ]

    readme_lower = readme.lower()

    detected = []

    for tech in keywords:
        if tech in readme_lower:
            detected.append(tech)

    return detected


def detect_project_type(languages, technologies):

    if "android" in technologies or "kotlin" in technologies:
        return "Aplicativo Mobile"

    if "react" in technologies:
        return "Aplicação Web Frontend"

    if "flask" in technologies or "django" in technologies:
        return "API ou Backend Web"

    if "python" in [l.lower() for l in languages]:
        return "Biblioteca ou Ferramenta Python"

    if "javascript" in [l.lower() for l in languages]:
        return "Aplicação JavaScript"

    return "Projeto de Software"


def summarize_project(readme, repo, languages, technologies):

    if is_readme_useless(readme):
        # fallback inteligente
        return generate_fallback_summary(repo, languages, technologies)

    cleaned = clean_readme(readme)

    prompt = f"""
Explique de forma simples o que este projeto faz:

{cleaned}

Resposta:
"""

    result = summarizer(
        prompt,
        max_new_tokens=120,
        temperature=0.3
    )

    return result[0]["generated_text"].split("Resposta:")[-1].strip()

def clean_readme(text):
    lines = text.split("\n")

    cleaned = []

    for line in lines:
        line = line.strip()

        # remove linhas inúteis
        if len(line) < 20:
            continue

        if "yarn" in line.lower():
            continue

        if "npm" in line.lower():
            continue

        if "http" in line.lower():
            continue

        cleaned.append(line)

    return "\n".join(cleaned[:30])

def is_readme_useless(text):
    keywords = [
        "create react app",
        "yarn start",
        "yarn build",
        "npm start",
        "available scripts"
    ]

    text_lower = text.lower()

    score = sum(1 for k in keywords if k in text_lower)

    return score >= 2

def generate_fallback_summary(repo, languages, technologies):

    lang = ", ".join(languages) if languages else "tecnologias diversas"
    tech = ", ".join(technologies) if technologies else ""

    return f"""
Este projeto chamado "{repo}" é uma aplicação desenvolvida utilizando {lang}.
Ele utiliza tecnologias como {tech} e tem como objetivo implementar funcionalidades
relacionadas ao seu domínio específico, possivelmente envolvendo interface interativa
ou manipulação de dados.

A estrutura sugere que se trata de um projeto voltado para aprendizado ou prática
de desenvolvimento utilizando essas tecnologias.
""".strip()
