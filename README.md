# Central Macatuba - Agent Marketplace

Catálogo oficial de pacotes, plugins, skills e ferramentas para agentes de IA mantidos ou aprovados para uso nos projetos da Central Macatuba.

Este repositório é um **catálogo Git**, não um Registry HTTP e não um monorepo de plugins. Cada pacote permanece em seu próprio repositório; o catálogo registra suas fontes, versões e metadados.

> A Central Macatuba é um projeto independente, sem vínculo com a Prefeitura Municipal de Macatuba.

## Consumir o Marketplace

Instale o [Agent Package Manager (APM)](https://microsoft.github.io/apm/) e registre este catálogo:

```bash
apm marketplace add centralmacatuba/agent-marketplace --name centralmacatuba
```

Quando houver pacotes publicados, instale um deles:

```bash
apm install <nome-do-pacote>@centralmacatuba
```

**Ainda não há pacotes publicados.** O catálogo está sendo preparado; não existem nomes de pacotes disponíveis para instalação neste momento.

Para consumir uma versão imutável do catálogo, registre uma tag de release:

```bash
apm marketplace add centralmacatuba/agent-marketplace#v1.0.0 --name centralmacatuba
```

## Formatos publicados

O manifesto habilita saídas para:

| Formato | Arquivo gerado | Consumidor |
|---|---|---|
| Claude | `.claude-plugin/marketplace.json` | Claude Code e clientes compatíveis |
| Codex | `.agents/plugins/marketplace.json` | Codex |
| GitHub Copilot CLI | `.github/plugin/marketplace.json` | GitHub Copilot CLI |

Os arquivos são gerados a partir de `apm.yml`. Não os edite manualmente.

## Desenvolvimento

Requisitos:
- APM CLI (versão usada na validação contínua fixada no workflow).
- Git.

Validar o catálogo:

```bash
apm marketplace check
```

Gerar os arquivos de Marketplace:

```bash
apm pack
```

Depois, revise e versione os artefatos gerados junto com `apm.yml`.

## Documentação

- [Começando](docs/getting-started.md)
- [Diretrizes para pacotes](docs/package-guidelines.md)
- [Contribuição](CONTRIBUTING.md)
- [Publicação e releases](docs/publishing.md)
- [Segurança](SECURITY.md)

## Licença

Distribuído sob a licença MIT. Consulte [LICENSE](LICENSE).
