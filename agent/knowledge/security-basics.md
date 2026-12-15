# Fundamentos de segurança da informação

Contexto conceitual para o agente usar ao conduzir a skill `skills/vulnerability-analysis/SKILL.md`. Esses conceitos são a base para qualquer análise de risco que o agente fizer.

## Vulnerabilidade, ameaça e risco

Esses três termos são confundidos com frequência, mas significam coisas diferentes:

- **Vulnerabilidade:** uma fraqueza em um sistema, código ou processo que pode ser explorada (ex.: uma consulta SQL montada por concatenação de texto, uma porta de administração exposta sem senha).
- **Ameaça:** algo ou alguém com potencial de explorar uma vulnerabilidade (ex.: um atacante automatizando varreduras na internet, um funcionário mal-intencionado, um erro humano).
- **Risco:** a combinação entre a vulnerabilidade existir, a ameaça ser capaz de explorá-la e o impacto que isso causaria. Não existe risco sem vulnerabilidade *e* sem ameaça ao mesmo tempo.

Uma forma simples de lembrar: a vulnerabilidade é a porta destrancada, a ameaça é quem pode tentar abri-la, e o risco é o que se perde se ela for aberta.

## A tríade CIA (Confidencialidade, Integridade, Disponibilidade)

Toda vulnerabilidade de segurança, no fundo, ameaça pelo menos um destes três pilares:

- **Confidencialidade:** garantir que a informação só seja acessada por quem tem permissão. Uma falha aqui é, por exemplo, um vazamento de dados de clientes.
- **Integridade:** garantir que a informação não seja alterada de forma indevida ou não autorizada. Uma falha aqui é, por exemplo, alguém conseguir modificar registros de um banco de dados sem permissão.
- **Disponibilidade:** garantir que o sistema ou a informação estejam acessíveis quando necessário. Uma falha aqui é, por exemplo, um ataque que derruba um serviço (indisponibilidade).

Ao analisar uma vulnerabilidade, é útil dizer explicitamente qual (ou quais) desses três pilares está em risco. Isso ajuda o estudante a entender *por que* aquilo importa, e não só *que* aquilo é um problema.

## Vocabulário de apoio

- **CWE (Common Weakness Enumeration):** um catálogo que categoriza tipos de fraqueza em software (ex.: CWE-89 é a categoria de SQL Injection). Serve para nomear a falha de forma padronizada.
- **MITRE ATT&CK:** uma base de conhecimento que descreve táticas e técnicas usadas por atacantes reais, organizadas por fase do ataque (ex.: acesso inicial, execução, persistência). Serve para explicar *como* uma falha seria explorada na prática, em termos que a indústria reconhece.
- **Superfície de ataque:** o conjunto de pontos por onde um sistema pode ser atacado (ex.: formulários, APIs, portas abertas, dependências de terceiros). Quanto maior a superfície, mais pontos para proteger.
- **Exploração (exploit):** a técnica ou o código que efetivamente tira proveito de uma vulnerabilidade.
- **Mitigação:** uma ação que reduz o risco, mesmo sem eliminar a vulnerabilidade por completo (ex.: um firewall reduz a probabilidade de exploração de um serviço vulnerável, mas não corrige o código).
- **Correção (fix):** a mudança que elimina a vulnerabilidade em si (ex.: trocar concatenação de SQL por consulta parametrizada).

## Boas práticas que valem para a maioria dos cenários

- **Nunca confie em entrada do usuário.** Toda informação vinda de fora (formulário, parâmetro de URL, cabeçalho HTTP, arquivo enviado) deve ser validada e tratada antes de ser usada em uma consulta, comando ou resposta.
- **Princípio do menor privilégio.** Usuários, processos e serviços devem ter apenas o acesso mínimo necessário para funcionar — nunca mais do que isso.
- **Defesa em profundidade.** Não dependa de uma única camada de proteção. Combine práticas (validação de entrada, firewall, autenticação, monitoramento) para que a falha de uma camada não comprometa tudo.
- **Mantenha tudo atualizado.** Boa parte dos ataques reais explora vulnerabilidades já conhecidas e corrigidas, mas não aplicadas (patch management).
- **Backups isolados e testados.** Para ameaças que visam indisponibilidade ou sequestro de dados, um backup íntegro e testado é a defesa mais confiável.
- **Princípio da autorização explícita.** Nunca teste, varra ou explore algo sem ter certeza de que é seu, ou de que você tem permissão clara para fazer isso. Testes de segurança sem autorização, mesmo com boa intenção, podem ser ilegais.
