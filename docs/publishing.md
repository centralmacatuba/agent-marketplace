# Publicação e releases

## Fonte de verdade

O arquivo raiz `apm.yml` contém o bloco `marketplace:` e a lista `packages:`. Os catálogos JSON são artefatos gerados pelo APM e devem ser versionados.

Saídas habilitadas:
- `.claude-plugin/marketplace.json`
- `.agents/plugins/marketplace.json`
- `.github/plugin/marketplace.json`

## Fluxo de atualização

1. Revise a origem, versão, licença e permissões do pacote.
2. Edite `marketplace.packages` em `apm.yml`.
3. Para preparar uma nova release, incremente a versão raiz `version` em `apm.yml` seguindo SemVer.
4. Execute `apm marketplace check` para verificar as referências.
5. Execute `apm pack` para gerar todos os formatos habilitados e atualizar os metadados de versão.
6. Execute os validadores e testes documentados no README.
7. Revise os diffs do manifesto e dos JSON e envie tudo em um Pull Request.
8. Após aprovação e merge, crie uma tag Git no formato `v{version}`.

O manifesto define `build.tagPattern: "v{version}"`. A tag da release deve corresponder à versão raiz do catálogo em `apm.yml`. Cada atualização publicada precisa incrementar essa versão; não reutilize uma tag existente.

## Primeira publicação

A primeira release pública só deve ser criada depois que:
- os três artefatos gerados estiverem presentes e atualizados;
- a validação automatizada estiver aprovada;
- a revisão de segurança e documentação estiver concluída;
- a versão do catálogo e a tag estiverem alinhadas.

O catálogo pode ter uma release estrutural vazia se isso for intencional e estiver claramente documentado. Não anuncie pacotes instaláveis enquanto `marketplace.packages` estiver vazio.
