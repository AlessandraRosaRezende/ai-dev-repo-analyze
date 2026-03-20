def generate_documentation(repo, project_type, languages, technologies, summary):

    doc = f"""
# Documentação automática

## Projeto
{repo}

## Tipo do projeto
{project_type}

## Linguagens utilizadas
{', '.join(languages)}

## Tecnologias identificadas
{', '.join(technologies)}

## Descrição

{summary}

## Possível utilização

Este projeto pode ser utilizado como referência para desenvolvedores
interessados nas tecnologias listadas acima ou para aprendizado
sobre implementação de soluções neste domínio.
"""

    return doc


def suggest_readme_improvements(readme):

    suggestions = []

    if "installation" not in readme.lower():
        suggestions.append("Adicionar seção de instalação.")

    if "usage" not in readme.lower():
        suggestions.append("Adicionar exemplos de uso do projeto.")

    if "license" not in readme.lower():
        suggestions.append("Adicionar informação de licença.")

    if "contributing" not in readme.lower():
        suggestions.append("Adicionar guia para contribuidores.")

    if len(readme) < 500:
        suggestions.append("Expandir a descrição do projeto.")

    return suggestions
