# Diretrizes para pacotes

Um pacote só pode ser listado quando for real, instalável, documentado e aprovado.

## Metadados obrigatórios

Cada entrada deve ter:
- nome único, estável e descritivo;
- descrição clara do que oferece;
- fonte Git verificável;
- versão/tag ou referência imutável;
- licença identificável;
- mantenedor ou projeto responsável;
- categoria quando exigida pelo formato de saída (por exemplo, Codex);
- ambientes/agentes compatíveis e requisitos conhecidos.

## Conteúdo e permissões

A revisão deve identificar se o pacote contém ou utiliza:
- skills, instruções, prompts e agentes;
- hooks e scripts executáveis;
- comandos e binários;
- servidores MCP ou LSP;
- chamadas de rede, APIs e serviços externos;
- acesso ao sistema de arquivos, variáveis de ambiente ou credenciais.

Permissões e efeitos colaterais devem estar documentados. Pacotes não podem incluir credenciais ou segredos.

## Versionamento e origem

Prefira releases SemVer com tags imutáveis. Use intervalos de versão somente quando o fluxo de release e a resolução do APM forem compreendidos e testados. Não use `main` ou outra branch mutável como referência de release sem justificativa e aprovação explícitas.

## Compatibilidade

Não presuma que um pacote funcione igualmente em Claude Code, Codex e GitHub Copilot. Registre os clientes e recursos realmente testados. Recursos exclusivos de uma ferramenta devem ser claramente identificados.

## Manutenção

Uma entrada pode ser atualizada, substituída ou removida se:
- a origem deixar de ser confiável ou mantida;
- houver vulnerabilidade sem mitigação adequada;
- a licença se tornar incompatível ou incerta;
- a versão deixar de ser instalável;
- a documentação ou compatibilidade estiver incorreta.
