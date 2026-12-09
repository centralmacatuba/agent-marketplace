# Começando

## O que é este repositório?

O `centralmacatuba/agent-marketplace` é um catálogo Git de pacotes para agentes de IA. Ele usa o [Agent Package Manager (APM)](https://microsoft.github.io/apm/) para descrever, validar e gerar os arquivos de Marketplace.

O catálogo não hospeda um Registry HTTP e não contém os próprios pacotes. Cada entrada aponta para uma fonte mantida separadamente.

## Registrar o catálogo

Instale o APM seguindo a documentação oficial e execute:

```bash
apm marketplace add centralmacatuba/agent-marketplace --name centralmacatuba
apm marketplace browse centralmacatuba
```

O catálogo está inicialmente vazio. O registro permite consultar o Marketplace, mas ainda não há pacotes para instalar. Pacotes serão adicionados em atualizações separadas, após revisão de origem, licença, permissões, documentação e compatibilidade.

Quando um pacote for publicado, instale-o pelo nome exibido em `apm marketplace browse`:

```bash
apm install <package-name>@centralmacatuba
```

## Usar uma release fixa

Depois que uma release do catálogo tiver sido publicada, registre-a usando a tag correspondente à versão declarada em `apm.yml`. Por exemplo, para a versão `0.1.0`:

```bash
apm marketplace add centralmacatuba/agent-marketplace#v0.1.0 --name centralmacatuba
```

O exemplo só funcionará depois que a tag `v0.1.0` existir no repositório. Tags de release devem ser criadas somente após a validação e aprovação da versão correspondente.

## Trabalhar no catálogo

1. Clone o repositório.
2. Edite `marketplace.packages` em `apm.yml` somente quando um pacote real tiver sido revisado e aprovado.
3. Execute `apm marketplace check`.
4. Execute `apm pack` para atualizar os arquivos JSON gerados.
5. Execute os testes locais descritos no README e revise todos os arquivos alterados.
6. Envie o manifesto e os artefatos gerados no mesmo Pull Request.

Consulte [Diretrizes para pacotes](package-guidelines.md), [Contribuição](../CONTRIBUTING.md) e [Publicação](publishing.md).
