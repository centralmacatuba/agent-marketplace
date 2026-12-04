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
3. Execute `apm marketplace check` para verificar as referências.
4. Execute `apm pack` para gerar todos os formatos habilitados.
5. Revise os diffs do manifesto e dos JSON.
6. Envie tudo em um Pull Request.
7. Após aprovação e merge, crie uma tag Git no formato `v{version}`.

O manifesto define `build.tagPattern: "v{version}"`. A tag da release deve corresponder à versão do catálogo.

## Primeira publicação

A primeira release pública só deve ser criada depois que:
- os três artefatos gerados estiverem presentes e atualizados;
- a validação automatizada estiver aprovada;
- a revisão de segurança e documentação estiver concluída;
- a versão do catálogo e a tag estiverem alinhadas.

Não publique uma release enquanto o catálogo estiver vazio, salvo se houver uma razão explícita para publicar apenas a estrutura inicial.
