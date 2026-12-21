# Fundamentos de Segurança da Informação

## Conceitos Base
- **Vulnerabilidade:** fraqueza em um sistema, processo ou controle que pode ser explorada.
- **Ameaça:** agente ou evento capaz de explorar uma vulnerabilidade (atacante, malware, desastre).
- **Risco:** probabilidade × impacto da exploração de uma vulnerabilidade por uma ameaça.

## Tríade CIA (CID)
- **Confidencialidade:** garantia de que a informação só é acessada por pessoas autorizadas.
- **Integridade:** garantia de que os dados não foram alterados de forma indevida.
- **Disponibilidade:** garantia de que sistemas e dados estão acessíveis quando necessários.

## Boas Práticas
- Validação e sanitização de entradas;
- Consultas parametrizadas (prevenção de SQL Injection);
- Princípio do menor privilégio;
- Autenticação multifator (MFA);
- Atualizações e patches regulares;
- Monitoramento e registro de logs;
- Backups testados e offline;
- Conscientização dos usuários.

## Referências
- OWASP Top 10
- MITRE ATT&CK (ex.: T1190 – Exploit Public-Facing Application)
- CWE (Common Weakness Enumeration)
