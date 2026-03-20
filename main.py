import sys
from analyzer import (
    extract_repo_info,
    download_readme,
    get_languages,
    detect_technologies,
    detect_project_type,
    summarize_project
)

from doc_generator import (
    generate_documentation,
    suggest_readme_improvements
)


def analyze_repo(url):

    user, repo = extract_repo_info(url)

    print("\n🔎 Analisando repositório...\n")

    readme = download_readme(user, repo)

    if not readme:
        print("README não encontrado.")
        return

    languages = get_languages(user, repo)

    technologies = detect_technologies(readme)

    project_type = detect_project_type(languages, technologies)

    summary = summarize_project(readme, repo, languages, technologies)

    documentation = generate_documentation(
        repo,
        project_type,
        languages,
        technologies,
        summary
    )

    suggestions = suggest_readme_improvements(readme)

    print("📦 Projeto:", repo)
    print("👤 Autor:", user)

    print("\n💻 Linguagens:")
    for lang in languages:
        print("-", lang)

    print("\n⚙️ Tecnologias:")
    for tech in technologies:
        print("-", tech)

    print("\n🧩 Tipo de projeto:")
    print(project_type)

    print("\n🧠 Resumo:\n")
    print(summary)

    print("\n📚 Documentação automática:\n")
    print(documentation)

    print("\n💡 Sugestões para melhorar o README:\n")

    if suggestions:
        for s in suggestions:
            print("-", s)
    else:
        print("README já possui boa estrutura.")


def main():

    if len(sys.argv) < 2:
        print("Uso:")
        print("python main.py https://github.com/user/repo")
        return

    analyze_repo(sys.argv[1])


if __name__ == "__main__":
    main()
