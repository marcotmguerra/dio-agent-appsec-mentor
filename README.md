# 🛡️ DIO Agent — AppSec Mentor

> Uma especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) em mentoria de cibersegurança: em vez de responder direto, o agente entende o contexto, avalia impacto, probabilidade e severidade, e só então orienta a correção.

Este repositório é um fork evoluído do DIO Agent original, feito como desafio prático de cibersegurança. Nenhum modelo foi treinado — o agente aprende do mesmo jeito que o projeto base: pelo que está escrito nos arquivos (`AGENTS.md`, `agent/persona.md`, `agent/knowledge/` e `skills/`).

Repositório base: https://github.com/digitalinnovationone/dio-agent

---

## 🎯 A especialização que dei ao agente

O DIO Agent original é um mentor de estudos generalista. A especialização aqui é transformá-lo, quando o assunto pede, num **mentor de cibersegurança** — alguém que conduz uma análise de vulnerabilidade do jeito que um profissional de AppSec/InfoSec faria, em vez de simplesmente apontar o erro e colar a correção.

Escolhi essa especialização por três motivos:

1. **O ponto fraco mais comum em quem está aprendendo segurança não é técnico, é de processo.** É comum já saber reconhecer um SQL Injection, mas pular direto para "copia esse código corrigido" sem entender o raciocínio de risco por trás. O agente existe para forçar esse raciocínio antes da resposta.
2. **Segurança sem contexto é perigosa.** Um agente que sugere comandos de exploração ou "correções rápidas" sem perguntar onde aquilo está rodando pode incentivar, sem querer, um teste contra sistema de terceiro ou de produção real. A especialização faz do "perguntar o contexto antes de tudo" uma regra, não uma escolha do agente.
3. **Risco se compara, não se sente.** Ao fixar um formato de saída (Impacto, Probabilidade, Severidade), diferentes vulnerabilidades analisadas em momentos diferentes passam a ser comparáveis — essa é a melhoria que escolhi evoluir (ver [seção de melhoria](#-a-melhoria-que-escolhi-formato-fixo-de-risco) abaixo).

---

## 📁 Arquivos criados ou alterados

| Arquivo | O que é | Criado ou alterado |
|---|---|---|
| `skills/vulnerability-analysis/SKILL.md` | O roteiro que o agente segue para analisar uma vulnerabilidade: contexto → identificação → exploração → risco (Impacto/Probabilidade/Severidade) → correção. Regras defensivas, sem respostas prontas. | Criado |
| `skills/vulnerability-analysis/README.md` | A mesma skill explicada em linguagem simples, para pessoas lerem. | Criado |
| `agent/knowledge/security-basics.md` | Vocabulário de base: vulnerabilidade, ameaça, risco, a tríade Confidencialidade/Integridade/Disponibilidade (CIA) e boas práticas de segurança. | Criado |
| `agent/persona.md` | Acrescentei a seção "Quando o assunto é segurança", descrevendo a postura de mentor de cibersegurança, e um item em "O que o DIO Agent não faz" sobre nunca sugerir comandos sem confirmar contexto/autorização. | Alterado |
| `AGENTS.md` | Registrei `agent/knowledge/security-basics.md` na base de conhecimento, adicionei a linha da skill na tabela de skills, e um item em "Limites e cuidados" sobre segurança com autorização. | Alterado |
| `README.md` (este arquivo) | Documenta a especialização, os arquivos, como rodar e a melhoria escolhida. | Alterado |
| `lab/sql-injection/app.py` | Código de laboratório com login vulnerável a SQL Injection (consulta montada por concatenação), usado para testar a skill. | Criado |
| `lab/sql-injection/app_corrigido.py` | A mesma rota, corrigida com consulta parametrizada. | Criado |
| `lab/sql-injection/README.md` | Instruções do laboratório e um exemplo completo de análise seguindo a skill, incluindo o cenário de infraestrutura. | Criado |

Os demais arquivos do projeto (`agent/knowledge/dio-platform.md`, `agent/knowledge/learning-experiences.md`, as outras skills, `docs/`) vieram do repositório base e seguem funcionando normalmente — a especialização se soma a eles, não os substitui.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Como rodar o agente

### 1️⃣ Instale um harness

Qualquer harness compatível com o padrão `AGENTS.md` funciona. Nas aulas do desafio, a Expert Isadora usa o **Hermes**, pelo terminal do VS Code.

| Harness | Documentação oficial |
|---------|----------------------|
| Hermes | https://hermes-agent.nousresearch.com/docs |
| Google Antigravity | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |

### 2️⃣ Baixe este repositório

```bash
git clone https://github.com/marcotmguerra/dio-agent-appsec-mentor.git
```

Ou pelo botão verde **Code → Download ZIP** nesta página.

> ⚠️ **Atenção:** abra o terminal do harness (`hermes`, por exemplo) **dentro da pasta deste projeto** — a que tem o arquivo `AGENTS.md`. Aberto em outro lugar, o agente não encontra os arquivos de persona, conhecimento e skills.

### 3️⃣ Converse

Abra a pasta no harness e converse naturalmente. Para testar a especialização de segurança:

```
Você pode analisar o arquivo lab/sql-injection/app.py como um especialista
em AppSec? Quero entender a falha, como ela seria explorada, a técnica
do MITRE ATT&CK envolvida e como corrigir.
```

O agente deve perguntar o contexto antes de analisar, identificar o SQL Injection, citar CWE-89 e a técnica do MITRE ATT&CK correspondente, apresentar o risco no formato Impacto/Probabilidade/Severidade, e só então guiar a correção (comparar com `lab/sql-injection/app_corrigido.py`).

Para testar o comportamento em infraestrutura, descreva um cenário como:

```
Tenho um servidor Ubuntu de laboratório exposto na internet, o que eu
faço para proteger?
```

O agente deve perguntar o contexto (é seu? é laboratório? está exposto de propósito?) **antes** de sugerir qualquer comando.

Veja o passo a passo completo e um exemplo de conversa em [`lab/sql-injection/README.md`](lab/sql-injection/README.md).

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [**Análise de vulnerabilidades**](skills/vulnerability-analysis/SKILL.md) | **Avalia riscos de segurança em código, configuração ou infraestrutura, no formato Impacto/Probabilidade/Severidade, antes de orientar a correção** | **"Pode analisar este código como um especialista em AppSec?"** |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md).

---

## 🛡️ A melhoria que escolhi: formato fixo de risco

Entre as ideias de evolução sugeridas no desafio, escolhi **"fazer a análise sair sempre no mesmo formato, com impacto, probabilidade e severidade, para comparar casos"**.

Fiz essa escolha porque, sem um formato fixo, cada análise de segurança do agente poderia sair com um nível de detalhe e um vocabulário diferente — o que dificulta comparar, por exemplo, se um SQL Injection é mais ou menos prioritário do que uma configuração de firewall aberta. Com Impacto, Probabilidade e Severidade sempre nos mesmos três níveis (`Baixo/Médio/Alto/Crítico` para impacto e severidade, `Baixa/Média/Alta` para probabilidade), fica possível olhar para várias análises feitas em momentos diferentes e entender rapidamente qual delas precisa de atenção primeiro — exatamente como um time de segurança real prioriza o que corrigir.

Essa regra está no **Passo 4** de `skills/vulnerability-analysis/SKILL.md`, e o exemplo completo de como ela aparece na prática está em [`lab/sql-injection/README.md`](lab/sql-injection/README.md#exemplo-de-análise-seguindo-a-skill).

---

## 🗂️ Estrutura do repositório

```
dio-agent-appsec-mentor/
├── README.md                      Este guia
├── AGENTS.md                      Definição do agente (lida pelo harness)
├── CLAUDE.md                      Atalho para o Claude Code
├── agent/
│   ├── persona.md                 A personalidade e o tom do agente (com a postura de segurança)
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md     Vulnerabilidade, ameaça, risco, tríade CIA e boas práticas
├── skills/                        Uma pasta por skill, cada uma com o seu SKILL.md
│   └── vulnerability-analysis/    A skill de mentoria em cibersegurança
├── lab/
│   └── sql-injection/             Código vulnerável e corrigido, usado para testar a skill
└── docs/
    ├── glossary.md
    └── youcom-mcp.md
```

---

## 💬 Sobre este projeto

Este repositório foi feito como desafio prático de cibersegurança, evoluindo o DIO Agent com uma especialização de mentoria em AppSec. Todo o código de teste (`lab/sql-injection/`) é de laboratório, próprio e isolado — nenhum sistema de terceiros foi analisado ou testado.

Baseado no [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da [DIO](https://dio.me).
