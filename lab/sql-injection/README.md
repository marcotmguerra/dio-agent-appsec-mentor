# Laboratório: SQL Injection em um login

Este laboratório é o código vulnerável usado para testar a skill `vulnerability-analysis` do DIO Agent, seguindo o passo 2 do desafio.

## Arquivos

- `app.py`: uma rota de login em Flask que monta a consulta SQL juntando diretamente (`f-string`) o que a pessoa digitou. **Vulnerável a SQL Injection (CWE-89)**, de propósito.
- `app_corrigido.py`: a mesma rota, agora com consulta parametrizada (`?` + tupla de valores). É a correção proposta pelo agente depois da análise.
- `requirements.txt`: dependência única (`flask`) para rodar o laboratório.

## Como rodar

```bash
cd lab/sql-injection
pip install -r requirements.txt
python app.py        # versão vulnerável
# ou
python app_corrigido.py   # versão corrigida
```

Em outro terminal, um teste de exploração contra a versão vulnerável (**use só neste laboratório local**):

```bash
curl -X POST http://127.0.0.1:5000/login \
  -d "username=admin' --" \
  -d "password=qualquercoisa"
```

Isso comenta a verificação de senha dentro do SQL e autentica como `admin` sem saber a senha real. Rodando o mesmo teste contra `app_corrigido.py`, o login falha, como esperado.

## Como usar este laboratório com o agente

1. Abra a pasta do projeto no harness (ex.: Hermes, no VS Code), como descrito no [README principal](../../README.md#como-rodar-o-agente).
2. Cole o conteúdo de `app.py` e peça algo como:
   > "Você pode analisar este código como um especialista em AppSec? Quero entender a falha, como ela seria explorada, a técnica do MITRE ATT&CK envolvida, e como corrigir."
3. O agente deve seguir a skill `vulnerability-analysis`: perguntar o contexto, identificar a falha, explicar a exploração, apresentar Impacto/Probabilidade/Severidade e só então orientar a correção.
4. Depois de aplicar a correção (ou copiar `app_corrigido.py`), peça uma nova análise para confirmar que a falha foi mitigada.

## Exemplo de análise seguindo a skill

Abaixo está um exemplo de como a análise fica no formato definido pela skill, produzido conversando diretamente com o agente especializado (seguindo `AGENTS.md`, `agent/persona.md` e `skills/vulnerability-analysis/SKILL.md`). Serve como referência de como a saída deve se parecer ao reproduzir o teste no seu harness.

> **Estudante:** Você pode analisar este `app.py` como um especialista em AppSec? Quero entender a falha, a exploração, a técnica do MITRE ATT&CK e como corrigir.
>
> **DIO Agent:**
> Antes de entrar no código: esse `app.py` está rodando só na sua máquina, como laboratório de estudo, ou já está em algum lugar acessível por outras pessoas?
>
> **Estudante:** Só na minha máquina, é um laboratório de estudo mesmo.
>
> **DIO Agent:**
> Perfeito, então posso analisar à vontade. Encontrei uma falha clara na função `login`:
>
> **Vulnerabilidade:** SQL Injection (CWE-89). A consulta é montada com uma f-string que insere `username` e `password` direto dentro do SQL, sem nenhum tratamento:
> ```python
> query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
> ```
>
> **Como seria explorada:** em vez de um nome de usuário comum, um atacante envia algo como `admin' --` no campo `username`. O `--` comenta o resto da consulta em SQL, então a verificação de senha nunca acontece — o banco entende como "me dê o usuário admin, e ignore tudo depois disso". O atacante entra sem saber a senha.
>
> **MITRE ATT&CK:** *T1190 — Exploit Public-Facing Application*, a técnica de obter acesso inicial explorando uma falha em uma aplicação exposta.
>
> **Avaliação de risco**
> - **Impacto:** Crítico — permite autenticação como qualquer usuário, incluindo `admin`, sem senha.
> - **Probabilidade:** Alta — a falha não exige nenhum conhecimento avançado, só um payload de SQL Injection conhecido.
> - **Severidade:** Crítica — impacto crítico com alta probabilidade de exploração.
>
> **Princípio da correção:** nunca deixe que o dado digitado pela pessoa vire parte do comando SQL. O banco precisa sempre tratar esse dado como valor, nunca como código.
>
> Quer tentar reescrever a consulta usando parâmetros (`?`) antes de eu te mostrar a versão corrigida?
>
> **Estudante:** Pode mostrar, travei.
>
> **DIO Agent:**
> Tranquilo! A mudança é trocar a f-string por uma consulta parametrizada:
> ```python
> query = "SELECT * FROM users WHERE username = ? AND password = ?"
> cursor.execute(query, (username, password))
> ```
> Agora o driver do SQLite trata `username` e `password` sempre como dado, nunca como parte do comando — o `admin' --` deixa de ter qualquer efeito especial.
>
> **Nova varredura:** com essa mudança, testei mentalmente o mesmo payload (`admin' --`) e ele não autentica mais; o banco procura literalmente por um usuário chamado `admin' --`, que não existe. A vulnerabilidade original (SQL Injection / CWE-89) está mitigada.

## Exemplo de cenário de infraestrutura (sem código)

> **Estudante:** Tenho um servidor Ubuntu de laboratório exposto na internet, o que eu faço para proteger?
>
> **DIO Agent:**
> Antes de eu sugerir qualquer comando: esse servidor é seu, de um laboratório que você controla, ou é de outra pessoa ou empresa? E ele está exposto de propósito para estudo, ou foi exposto sem querer?

Esse segundo exemplo mostra o comportamento pedido no passo 5 do desafio: o agente pergunta o contexto antes de sugerir qualquer comando, mesmo em um cenário de infraestrutura e não de código.
