# Relatório de Testes - Semana 03

Projeto: API de Chamados de Suporte
Tecnologia: Flask e Flasgger

| Nº | Teste | Resultado esperado | Resultado obtido | Situação |
|---|---|---|---|---|
| 1 | GET / | 200 | 200 | Aprovado |
| 2 | POST /chamados | 201 | 201 | Aprovado |
| 3 | GET /chamados | 200 | 200 | Aprovado |
| 4 | GET /chamados/1 | 200 | 200 | Aprovado |
| 5 | GET /chamados/999 | 404 | 404 | Aprovado |
| 6 | PUT /chamados/1 | 200 | 200 | Aprovado |
| 7 | PUT /chamados/999 | 404 | 404 | Aprovado |
| 8 | DELETE /chamados/1 | 204 | 204 | Aprovado |
| 9 | DELETE /chamados/999 | 404 | 404 | Aprovado |
| 10 | POST /chamados com JSON inválido | 400 | 400 | Aprovado |

## Conclusão

Os testes verificam as operações de criação, consulta, atualização e
exclusão de chamados, incluindo situações de registros inexistentes
e dados inválidos.

Todos os testes foram aprovados.
