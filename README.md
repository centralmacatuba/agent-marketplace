# Central Macatuba Agent Marketplace

> Planejamento oficial do catálogo de agentes, plugins, skills e ferramentas de IA da Central Macatuba.

## Objetivo

O `centralmacatuba/agent-marketplace` será o catálogo público e curado para descoberta e distribuição de capacidades reutilizáveis destinadas a agentes de desenvolvimento e automação utilizados nos projetos da Central Macatuba.

O repositório será independente dos projetos que publicam os pacotes. Sua responsabilidade principal será catalogar fontes, metadados, versões e categorias, utilizando o [Agent Package Manager (APM)](https://microsoft.github.io/apm/) como ferramenta de autoria e distribuição.

O Marketplace é um projeto independente da Prefeitura Municipal de Macatuba e não possui vínculo institucional com ela.

## Princípios

- **Catálogo, não monorepo:** os pacotes serão mantidos em repositórios próprios; este repositório apenas os referencia.
- **Sem pacotes fictícios:** uma entrada só será adicionada quando existir um pacote real, revisado, documentado e instalável.
- **Segurança por padrão:** revisar origem, permissões, dependências, executáveis e licenças antes de incluir qualquer pacote.
- **Reprodutibilidade:** usar referências versionadas e releases imutáveis sempre que possível.
- **Interoperabilidade:** gerar os formatos de Marketplace compatíveis com os clientes suportados pelo APM.
- **Governança transparente:** documentar critérios de inclusão, manutenção, suporte e descontinuação.
- **Sem Registry próprio inicialmente:** GitHub será a hospedagem do catálogo e dos repositórios dos pacotes. Um Registry HTTP próprio só será considerado se houver necessidade concreta.

## Escopo do catálogo

O Marketplace poderá catalogar, conforme compatibilidade e maturidade de cada pacote:

- Plugins para GitHub Copilot, Claude Code e Codex.
- Skills e instruções compartilhadas.
- Agentes especializados e prompts.
- Integrações e configurações MCP.
- Configurações de servidores LSP.
- Ferramentas e fluxos de trabalho para desenvolvimento, documentação, DevOps e segurança.

A inclusão no catálogo não implica que todos os clientes suportem todos os recursos de um pacote. Cada entrada deverá documentar os ambientes compatíveis e os requisitos.

## Organização planejada

- Repositório: `centralmacatuba/agent-marketplace`
- Branch principal: `principal`
- Manifesto de autoria: `apm.yml`
- Catálogos gerados: conforme os formatos habilitados em `marketplace.outputs`.
- Documentação: `docs/`
- Automação: `.github/workflows/`

O `apm.yml` será a fonte de verdade. Os arquivos `marketplace.json` serão artefatos gerados pelo comando `apm pack` e deverão ser versionados junto com o manifesto.

## Compatibilidade planejada

Inicialmente, preparar saídas para:

| Formato | Caminho gerado | Destino |
|---|---|---|
| Claude Marketplace | `.claude-plugin/marketplace.json` | Claude Code e clientes compatíveis |
| Codex Marketplace | `.agents/plugins/marketplace.json` | Codex |
| Copilot CLI Marketplace | `.github/plugin/marketplace.json` | GitHub Copilot CLI |

A compatibilidade efetiva deverá ser verificada por pacote e por versão dos clientes. Não se presume que todos os recursos sejam portáveis entre ambientes.

## Critérios para inclusão de pacotes

Antes de adicionar uma entrada, o pacote deverá:

1. Estar em um repositório acessível e sob manutenção identificável.
2. Ter propósito, escopo, instruções de instalação e documentação claros.
3. Declarar ferramentas, permissões, acessos externos e executáveis necessários.
4. Ter suas dependências e fontes revisadas.
5. Ter licença compatível e claramente identificada.
6. Ter versões ou referências imutáveis adequadas para consumo.
7. Ser testado em pelo menos um fluxo real de instalação.
8. Informar os ambientes e recursos compatíveis, limitações e requisitos.

Pacotes com executáveis, hooks, MCP servers ou acesso a dados sensíveis exigirão revisão adicional. Nenhum segredo, token ou credencial deverá ser incluído no pacote ou no catálogo.

## Roadmap

### Fase 1 — Fundação do Marketplace
- [ ] Criar o manifesto `apm.yml` com metadados e proprietário.
- [ ] Habilitar as saídas Claude, Codex e Copilot.
- [ ] Gerar e versionar os catálogos JSON.
- [ ] Criar documentação de uso, contribuição, publicação e segurança.
- [ ] Adicionar validação automatizada do manifesto e dos artefatos gerados.

### Fase 2 — Primeiro pacote
- [ ] Definir o primeiro pacote real e seu repositório.
- [ ] Revisar conteúdo, dependências, permissões e licença.
- [ ] Testar instalação em um projeto consumidor.
- [ ] Adicionar a entrada ao catálogo somente após aprovação.

### Fase 3 — Expansão
- [ ] Avaliar pacotes de API, Mcraft, documentação, DevOps e segurança.
- [ ] Definir processo de manutenção, atualização e descontinuação.
- [ ] Publicar releases versionadas do catálogo.

### Fase 4 — Evolução
- [ ] Avaliar métricas de adoção e necessidades dos consumidores.
- [ ] Considerar políticas organizacionais e automação adicional.
- [ ] Reavaliar a necessidade de um Registry HTTP próprio apenas se Git e os catálogos não atenderem aos requisitos.

## Fluxo de contribuição e publicação

1. Propor ou atualizar uma entrada por Pull Request.
2. Revisar origem, metadados, compatibilidade, licença e segurança.
3. Validar o manifesto com `apm marketplace check`.
4. Gerar os catálogos com `apm pack`.
5. Conferir e versionar os artefatos gerados.
6. Após aprovação, publicar uma release Git com tag imutável.

## Documentação oficial

- [APM — documentação](https://microsoft.github.io/apm/)
- [Publicar em um Marketplace](https://microsoft.github.io/apm/producer/publish-to-a-marketplace/)
- [Referência do comando apm marketplace](https://microsoft.github.io/apm/reference/cli/marketplace/)
- [Instalar a partir de Marketplaces](https://microsoft.github.io/apm/consumer/installing-from-marketplaces/)

---

Este README registra o planejamento inicial do repositório. A implementação técnica será desenvolvida em uma branch de trabalho e submetida por Pull Request para `principal`.
