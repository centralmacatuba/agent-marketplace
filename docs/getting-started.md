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

O catálogo ainda não possui pacotes publicados. A instalação de pacotes só estará disponível depois que entradas reais forem revisadas e adicionadas.

## Usar uma release fixa

Para projetos que precisam reproduzir exatamente a mesma versão do catálogo, use uma tag:

```bash
apm marketplace add centralmacatuba/agent-marketplace#v1.0.0 --name centralmacatuba
```

Tags de release devem ser criadas somente após a validação e aprovação da versão correspondente.

## Trabalhar no catálogo

1. Clone o repositório.
2. Edite o bloco `marketplace.packages` em `apm.yml` somente quando houver um pacote aprovado.
3. Execute `apm marketplace check`.
4. Execute `apm pack` para atualizar os arquivos JSON gerados.
5. Revise e envie todos os arquivos alterados em um Pull Request.

Consulte [Diretrizes para pacotes](package-guidelines.md) e [Publicação](publishing.md).
