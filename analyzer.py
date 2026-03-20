import requests
from transformers import pipeline

summarizer = pipeline("summarization")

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


def summarize_project(readme):

    text = readme[:1000]

    result = summarizer(
        text,
        max_length=120,
        min_length=40,
        do_sample=False
    )

    return result[0]["summary_text"]
