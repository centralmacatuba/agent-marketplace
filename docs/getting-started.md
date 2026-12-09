# Começando

## O que é este repositório?

O centralmacatuba/agent-marketplace é um catálogo Git de pacotes para agentes de IA. Ele usa o [Agent Package Manager (APM)](https://microsoft.github.io/apm/) para descrever, validar e gerar os arquivos de Marketplace.

O catálogo não hospeda um Registry HTTP e não contém os próprios pacotes. Cada entrada aponta para uma fonte mantida separadamente.

## Registrar o catálogo

Instale o APM seguindo a documentação oficial e execute:

```bash
apm marketplace add centralmacatuba/agent-marketplace --name centralmacatuba
apm marketplace browse centralmacatuba
```

O catálogo publica atualmente centralmacatuba-mcp e centralmacatuba-api-lsp. Consulte a listagem para ver os pacotes disponíveis e suas informações.

Para instalar um pacote:

```bash
apm install <package-name>@centralmacatuba
```

**Atenção aos binários de execução:** o APM instala o pacote Git e prepara as configurações do agente; ele não publica nem instala automaticamente os binários npm referenciados pelos skills. A conexão MCP local depende de @centralmacatuba/api@0.1.0 e @centralmacatuba/mcp@0.1.0. A conexão LSP depende de @centralmacatuba/api-lsp@0.1.1, cuja publicação é uma etapa separada do repositório de origem. Confirme as versões no npm antes de habilitar essas conexões. Para o MCP, o skill também descreve a implementação PHP remota por Streamable HTTP.

## Usar uma release fixa

Depois que uma release do catálogo tiver sido publicada, registre-a usando a tag correspondente à versão declarada em apm.yml. Por exemplo, para a versão 0.1.0:

```bash
apm marketplace add centralmacatuba/agent-marketplace#v0.1.0 --name centralmacatuba
```

O exemplo só funcionará depois que a tag v0.1.0 existir no repositório. Tags de release devem ser criadas somente após a validação e aprovação da versão correspondente.

## Verificar atualizações das fontes

Os pacotes são fixados por SHA completo para garantir instalações reproduzíveis. O workflow semanal **Check Marketplace Sources** compara os pins com as branches de desenvolvimento de cada pacote e alerta quando ficam para trás. Ele também consulta o npm para verificar as versões exigidas pelos comandos locais. Execute-o manualmente em GitHub Actions quando quiser antecipar essa verificação.

A atualização dos pins é deliberada: o workflow não altera apm.yml, não cria commits e não modifica os repositórios de origem.

## Trabalhar no catálogo

1. Clone o repositório.
2. Edite marketplace.packages em apm.yml somente quando um pacote real tiver sido revisado e aprovado.
3. Execute apm marketplace check.
4. Execute apm pack para atualizar os arquivos JSON gerados.
5. Execute os testes locais descritos no README e revise todos os arquivos alterados.
6. Envie o manifesto e os artefatos gerados no mesmo Pull Request.

Consulte [Diretrizes para pacotes](package-guidelines.md), [Contribuição](../CONTRIBUTING.md) e [Publicação](publishing.md).
