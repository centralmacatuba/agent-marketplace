# Contribuição

Obrigado por contribuir com o Central Macatuba Agent Marketplace.

## Antes de propor um pacote

Leia [as diretrizes para pacotes](docs/package-guidelines.md) e [a política de segurança](SECURITY.md). O catálogo não aceita entradas fictícias, pacotes sem origem verificável ou pacotes cuja finalidade e permissões não estejam documentadas.

## Pull Requests

1. Abra uma proposta descrevendo o pacote, sua finalidade e seu público.
2. Informe o repositório de origem, versão/tag, licença, mantenedores e ambientes compatíveis.
3. Documente comandos executáveis, hooks, MCP servers, acesso à rede, arquivos e permissões necessários.
4. Atualize o bloco `marketplace.packages` de `apm.yml` somente para adicionar, alterar ou remover pacotes aprovados.
5. Se a alteração fizer parte de uma nova release do catálogo, incremente também a versão raiz `version` em `apm.yml` seguindo SemVer (patch, minor ou major, conforme o impacto).
6. Execute `apm marketplace check` e `apm pack`.
7. Execute os testes e validadores documentados no README; revise todos os artefatos gerados.
8. Envie `apm.yml` e os artefatos gerados no mesmo Pull Request.

## Regras

- Não adicione tokens, credenciais, dados pessoais ou segredos.
- Prefira tags de release imutáveis e versões SemVer.
- Não use branches mutáveis como referência de release, salvo justificativa explícita.
- Não altere manualmente os JSON gerados; ajuste `apm.yml` e execute `apm pack`.
- Não adicione um pacote sem revisar licença, origem e dependências.
- Mantenha o escopo do Marketplace como catálogo; não copie o código dos pacotes para este repositório.
- Preserve a consistência entre `apm.yml`, os três formatos gerados e a documentação.

## Validação local

```bash
apm marketplace check
apm pack
python -m pip install jsonschema==4.23.0 PyYAML==6.0.2
python scripts/validate_marketplace.py --validate
python -m unittest discover --start-directory tests --verbose
```

## Releases

Para publicar uma nova versão do catálogo:
1. Incremente a versão raiz em `apm.yml`.
2. Execute `apm pack` para atualizar os metadados gerados.
3. Valide e faça merge da alteração.
4. Crie a tag `v{version}` correspondente à versão aprovada, por exemplo `v0.1.1` para a versão `0.1.1`.

A tag deve apontar para o commit que contém os manifestos gerados correspondentes à versão.
