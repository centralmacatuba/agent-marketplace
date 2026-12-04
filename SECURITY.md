# Security Policy

A segurança dos pacotes listados neste Marketplace é parte do processo de curadoria. A inclusão no catálogo não constitui garantia absoluta de segurança.

## Reportar uma vulnerabilidade

Não publique detalhes de uma vulnerabilidade em uma issue pública.

Use o recurso **Private vulnerability reporting** na aba Security deste repositório, quando disponível. Inclua:
- pacote e versão/ref afetados;
- impacto e condições necessárias para reproduzir;
- passos de reprodução ou prova de conceito segura;
- possíveis mitigações.

Se o recurso de reporte privado não estiver disponível, consulte o perfil da organização mantenedora para obter um canal privado de contato. Não envie segredos ou dados pessoais no reporte.

## Revisão dos pacotes

Antes da inclusão, os mantenedores devem avaliar:
- procedência e controle do repositório de origem;
- licença e atividade de manutenção;
- dependências e referências de versão;
- hooks, scripts, binários e comandos executáveis;
- servidores MCP/LSP, permissões, rede e acesso a dados;
- documentação de configuração e remoção.

Consumidores devem revisar as permissões e o código de cada pacote antes de instalá-lo. Não coloque credenciais em manifests, skills, prompts ou arquivos versionados.
