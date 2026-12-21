# 🛡️ GuardAI – Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades

Projeto evoluído a partir do repositório base [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent), especializando o agente para atuar como mentor de cibersegurança defensiva (AppSec / SecOps) na análise de vulnerabilidades.

---

## 🎯 1. Especialização dada ao agente (e por quê)

O agente foi especializado em **análise de vulnerabilidades com postura defensiva**, com foco em **AppSec e SecOps**. Essa especialização foi escolhida porque permite transformar o agente em um mentor técnico capaz de:

- **Entender o contexto antes de agir:** perguntar stack, ambiente (laboratório ou produção), exposição de rede e autorização antes de sugerir qualquer comando ou correção;
- **Avaliar risco de forma estruturada:** classificar **Impacto**, **Probabilidade** e **Severidade**;
- **Fundamentar a análise em referências conhecidas:** OWASP Top 10, CWE e técnicas do **MITRE ATT&CK**;
- **Entregar remediação segura:** reescrever o código corrigido, explicar a mitigação e orientar como validar a correção.

---

## 📂 2. Arquivos criados ou alterados

| Arquivo | Ação | Finalidade |
|---|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Criado | Roteiro defensivo que o agente segue para analisar vulnerabilidades (perguntas de contexto, impacto/probabilidade/severidade, MITRE ATT&CK, remediação). |
| `skills/vulnerability-analysis/README.md` | Criado | Explicação da skill para pessoas, com objetivo e forma de uso. |
| `agent/knowledge/security-basics.md` | Criado | Base de conhecimento com definições de vulnerabilidade, ameaça, risco, tríade CID (Confidencialidade, Integridade e Disponibilidade) e boas práticas. |
| `agent/persona.md` | Alterado | Adicionado trecho de persona voltado à cibersegurança defensiva (AppSec/SecOps) e uso da skill `vulnerability-analysis`. |
| `AGENTS.md` | Alterado | Incluída a linha da skill `vulnerability-analysis` na tabela de skills para orientar quando o agente deve utilizá-la. |
| `app.py` | Criado | Código fictício de laboratório contendo vulnerabilidade de **SQL Injection** por concatenação de strings para testar o agente. |

---

## 🧪 3. Cenário de teste (`app.py`)

O arquivo `app.py` implementa um login simulado com Flask que monta a consulta SQL concatenando diretamente a entrada do usuário:

```python
query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"
```

Ao solicitar a análise, o agente com a skill `vulnerability-analysis` deve:
1. Perguntar o contexto antes de sugerir comandos;
2. Identificar a falha de **SQL Injection (CWE-89 / OWASP A03:2021)**;
3. Explicar em alto nível como a falha poderia ser explorada;
4. Mapear para o **MITRE ATT&CK (T1190 – Exploit Public-Facing Application)**;
5. Classificar Impacto, Probabilidade e Severidade;
6. Reescrever o código com **consulta parametrizada**;
7. Orientar a validação pós-correção.

---

## 💡 4. Melhoria escolhida

Além da skill padrão, foi escolhida a melhoria de **padronização da saída das análises** no formato fixo:

- **Impacto:** Alto / Médio / Baixo
- **Probabilidade:** Alta / Média / Baixa
- **Severidade:** Crítica / Alta / Média / Baixa
- **Referência:** OWASP / CWE / MITRE ATT&CK
- **Remediação + validação**

Isso permite comparar diferentes casos de vulnerabilidade de forma objetiva, além de obrigar o agente a fazer perguntas de contexto antes de recomendar qualquer comando — exatamente como um profissional de segurança faria.

---

## ▶️ 5. Como rodar o agente no Hermes

1. Instale o **Hermes** conforme a documentação indicada no repositório base.
2. Clone o seu repositório (ou baixe como ZIP):
   ```bash
   git clone https://github.com/lnegrito747/guardai-analise-vulnerabilidades.git
cd guardai-analise-vulnerabilidades
   ```
3. **Importante:** abra o terminal **já dentro da pasta do projeto** — se o Hermes for iniciado em outro diretório, ele não encontrará os arquivos da skill, da persona e da base de conhecimento.
4. Inicie o Hermes:
   ```bash
   hermes
   ```
5. Prompt para testar a análise do `app.py`:
   ```text
   Atue como especialista em AppSec usando a skill vulnerability-analysis.
   Analise o arquivo app.py, identifique a vulnerabilidade, explique a exploração,
   cite a técnica do MITRE ATT&CK e reescreva o código corrigido.
   ```
6. Prompt para testar as perguntas de contexto:
   ```text
   Tenho um servidor Ubuntu de laboratório exposto na internet e suspeito de uma falha de configuração. Como devo proceder?
   ```
   O comportamento esperado é que o agente **pergunte o contexto** (serviços expostos, versão, se há autorização, logs etc.) antes de sugerir qualquer comando.

---

## 📸 6. Evidências (prints)

Recomenda-se anexar capturas de tela na pasta `/images` demonstrando:
- A análise do `app.py` pelo agente;
- As perguntas de contexto feitas antes das recomendações;
- A versão corrigida do código com consulta parametrizada;
- (Opcional) A mesma pergunta em um chat genérico, para comparação.

---

## ✅ 7. Checklist de entrega
- [x] Skill nova possui `SKILL.md` com `name` e `description`;
- [x] Skill registrada na tabela do `AGENTS.md`;
- [x] Testes realizados apenas com código e ambiente de laboratório próprios;
- [x] Todos os arquivos citados neste README existem no repositório;
- [x] Repositório público na conta do autor.

---

## 🔗 Referências
- [DIO Agent – Repositório Base](https://github.com/digitalinnovationone/dio-agent)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [MITRE ATT&CK – T1190](https://attack.mitre.org/techniques/T1190/)
- [CWE-89: SQL Injection](https://cwe.mitre.org/data/definitions/89.html)
