# Central Macatuba - Agent Marketplace

Catálogo oficial de pacotes, plugins, skills e ferramentas para agentes de IA mantidos ou aprovados para uso nos projetos da Central Macatuba.

Este repositório é um **catálogo Git**, não um Registry HTTP e não um monorepo de plugins. Cada pacote permanece em seu próprio repositório; o catálogo registra suas fontes, versões e metadados.

> A Central Macatuba é um projeto independente, sem vínculo com a Prefeitura Municipal de Macatuba.

## Consumir o Marketplace

Instale o [Agent Package Manager (APM)](https://microsoft.github.io/apm/) e registre este catálogo:

```bash
apm marketplace add centralmacatuba/agent-marketplace --name centralmacatuba
```

Instale um pacote:

```bash
apm install centralmacatuba-mcp@centralmacatuba
apm install centralmacatuba-api-lsp@centralmacatuba
```

## Pacotes

| Pacote | Conteúdo | Requisitos importantes |
|---|---|---|
| `centralmacatuba-mcp` | MCP TypeScript local via STDIO e MCP PHP remoto via Streamable HTTP | A versão `@centralmacatuba/mcp@0.1.0` precisa estar publicada no npm para iniciar a conexão local. O endpoint PHP remoto já está configurado. |
| `centralmacatuba-api-lsp` | LSP para arquivos `.http`, `.rest`, TypeScript e JavaScript | A versão `@centralmacatuba/api-lsp@0.1.0` precisa estar publicada no npm; Node.js 22 ou superior. A SDK pública `@centralmacatuba/api` é necessária para o contrato padrão e inteligência da SDK. |

As entradas atuais estão fixadas em commits específicos dos repositórios de origem. Serão migradas para tags SemVer imutáveis quando as integrações forem aprovadas e os releases correspondentes estiverem disponíveis.

O APM configura as conexões MCP e LSP. Para LSP, o APM escreve a configuração do cliente, mas não instala o binário; os pacotes são iniciados por `npx` quando publicados. Os dois servidores MCP têm ferramentas sobrepostas e devem ser tratados como implementações alternativas para uma operação, não como fontes para duplicar chamadas.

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
