# Central Macatuba - Agent Marketplace

Catálogo Git de pacotes, plugins, skills e ferramentas para agentes de IA mantidos ou aprovados para uso nos projetos da Central Macatuba.

Este repositório é um **catálogo Git**, não um Registry HTTP e não um monorepo de plugins. Cada pacote permanece em seu próprio repositório; o catálogo registra suas fontes, versões e metadados.

> A Central Macatuba é um projeto independente, sem vínculo com a Prefeitura Municipal de Macatuba.

## Consumir o Marketplace

Instale o [Agent Package Manager (APM)](https://microsoft.github.io/apm/) e registre este catálogo:

```bash
apm marketplace add centralmacatuba/agent-marketplace --name centralmacatuba
apm marketplace browse centralmacatuba
```

O catálogo publica atualmente dois pacotes:
- `centralmacatuba-mcp`: integração de agentes com os serviços públicos da Central Macatuba por meio do MCP.
- `centralmacatuba-api-lsp`: inteligência de linguagem baseada no OpenAPI e no SDK público para arquivos HTTP e projetos TypeScript/JavaScript.

Para instalar um pacote:

```bash
apm install <package-name>@centralmacatuba
```

## Formatos publicados

O manifesto habilita saídas para:

| Formato | Arquivo gerado | Consumidor |
|---|---|---|
| Claude | `.claude-plugin/marketplace.json` | Claude Code e clientes compatíveis |
| Codex | `.agents/plugins/marketplace.json` | Codex |
| GitHub Copilot CLI | `.github/plugin/marketplace.json` | GitHub Copilot CLI |

Os arquivos são gerados a partir de `apm.yml`. Não os edite manualmente. O schema público `marketplace.schema.json` descreve os formatos JSON gerados; ele não substitui a validação do manifesto pelo APM.

## Desenvolvimento

Requisitos:
- APM CLI 0.39.4 (versão fixada na CI).
- Python 3.10 ou superior.
- Git.

Validar o catálogo e suas referências:

```bash
apm marketplace check
```

Gerar os arquivos de Marketplace:

```bash
apm pack
```

Validar os artefatos gerados e executar os testes do schema:

```bash
python -m pip install jsonschema==4.23.0 PyYAML==6.0.2
python scripts/validate_marketplace.py --validate
python -m unittest discover --start-directory tests --verbose
```

Antes de executar `apm pack` na CI, o validador remove os artefatos rastreados para garantir que o APM realmente os recrie. Depois, confere os caminhos configurados em `apm.yml`, o schema, a lista de pacotes e a sincronização com o commit.

## Documentação

- [Começando](docs/getting-started.md)
- [Diretrizes para pacotes](docs/package-guidelines.md)
- [Contribuição](CONTRIBUTING.md)
- [Publicação e releases](docs/publishing.md)
- [Segurança](SECURITY.md)

## Licença

Distribuído sob a licença MIT. Consulte [LICENSE](LICENSE).
