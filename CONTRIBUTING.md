# Contributing

Obrigado por contribuir com o Central Macatuba Agent Marketplace.

## Antes de propor um pacote

Leia [as diretrizes para pacotes](docs/package-guidelines.md) e [a política de segurança](SECURITY.md). O catálogo não aceita entradas fictícias, pacotes sem origem verificável ou pacotes cuja finalidade e permissões não estejam documentadas.

## Pull Requests

1. Abra uma proposta descrevendo o pacote, sua finalidade e seu público.
2. Informe o repositório de origem, versão/tag, licença, mantenedores e ambientes compatíveis.
3. Documente comandos executáveis, hooks, MCP servers, acesso à rede, arquivos e permissões necessários.
4. Atualize somente o bloco `marketplace.packages` de `apm.yml` para adicionar ou alterar entradas.
5. Gere os catálogos com `apm pack`.
6. Execute `apm marketplace check` e revise todos os arquivos gerados.
7. Envie o manifesto e os artefatos gerados no mesmo Pull Request.

## Regras

- Não adicione tokens, credenciais, dados pessoais ou segredos.
- Prefira tags de release imutáveis e versões SemVer.
- Não use branches mutáveis como referência de release, salvo justificativa explícita.
- Não altere manualmente os JSON gerados; ajuste `apm.yml` e execute `apm pack`.
- Não adicione um pacote sem revisar licença, origem e dependências.
- Mantenha o escopo do Marketplace como catálogo; não copie o código dos pacotes para este repositório.

## Validação local

```bash
apm marketplace check
apm pack
```

Os workflows do GitHub Actions também validam as alterações propostas.
