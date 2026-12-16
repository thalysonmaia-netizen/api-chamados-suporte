# Relatório de Testes – Semana 05

Projeto: API de Chamados de Suporte
Aluno: Thalyson de Sousa Batista Maia

## 1. Cadastro válido

Requisição: POST /chamados

Dados enviados:
- titulo: Teste de validação
- descricao: Chamado criado para testar a atividade semana 05
- solicitante: Thalyson
- prioridade: media

Resultado esperado: HTTP 201 Created.

Resultado observado: HTTP 201 Created. O chamado foi criado com ID 3 e status aberto.

Situação: Aprovado.

## 2. Campo obrigatório ausente

Requisição: POST /chamados

Resultado esperado: HTTP 400 Bad Request.

Resultado observado: HTTP 400. A API informou que descricao é obrigatório.

Situação: Aprovado.

## 3. Prioridade inválida

Requisição: POST /chamados

Valor enviado: urgente.

Resultado esperado: HTTP 400 Bad Request.

Resultado observado: HTTP 400. A API informou os valores permitidos.

Situação: Aprovado.

## 4. Campo nulo

Requisição: POST /chamados

Valor enviado: descricao = null.

Resultado esperado: HTTP 400 Bad Request.

Resultado observado: HTTP 400. A API informou que o campo não pode ser nulo.

Situação: Aprovado.

## 5. Tipo incorreto

Requisição: POST /chamados

Valor enviado: titulo = 123.

Resultado esperado: HTTP 400 Bad Request.

Resultado observado: HTTP 400. A API informou que o campo deve ser um texto.

Situação: Aprovado.

## 6. Texto vazio

Requisição: POST /chamados

Valor enviado: titulo contendo apenas espaços.

Resultado esperado: HTTP 400 Bad Request.

Resultado observado: HTTP 400. A API informou que o campo não pode estar vazio.

Situação: Aprovado.

## 7. Campo extra

Requisição: POST /chamados

Campo adicional enviado: status.

Resultado esperado: HTTP 400 Bad Request.

Resultado observado: HTTP 400. A API informou que status não é permitido no cadastro.

Situação: Aprovado.

## 8. Atualização válida

Requisição: PUT /chamados/3

Resultado esperado: HTTP 200 OK.

Resultado observado: HTTP 200. O chamado 3 foi atualizado com prioridade alta e status em_andamento.

Situação: Aprovado.

## 9. Consulta após atualização

Requisição: GET /chamados/3

Resultado esperado: HTTP 200 OK.

Resultado observado: HTTP 200. Os dados atualizados foram retornados.

Situação: Aprovado.

## 10. Status inválido na atualização

Requisição: PUT /chamados/3

Valor enviado: concluido.

Resultado esperado: HTTP 400 Bad Request.

Resultado observado: HTTP 400. A API informou os status permitidos.

Situação: Aprovado.

## 11. Preservação dos dados após atualização inválida

Requisição: GET /chamados/3

Resultado esperado: HTTP 200, com os dados anteriores preservados.

Resultado observado: HTTP 200. O chamado permaneceu com status em_andamento e prioridade alta.

Situação: Aprovado.

## 12. Exclusão de ID inexistente

Requisição: DELETE /chamados/9999

Resultado esperado: HTTP 404 Not Found.

Resultado observado: HTTP 404. A API informou que o chamado não foi encontrado.

Situação: Aprovado.

## 13. Exclusão de chamado existente

Requisição: DELETE /chamados/3

Resultado esperado: HTTP 204 No Content.

Resultado observado: HTTP 204. O chamado foi excluído sem conteúdo na resposta.

Situação: Aprovado.

## 14. Consulta após exclusão

Requisição: GET /chamados/3

Resultado esperado: HTTP 404 Not Found.

Resultado observado: HTTP 404. O chamado não foi encontrado.

Situação: Aprovado.

## 15. Consulta de ID inexistente

Requisição: GET /chamados/9999

Resultado esperado: HTTP 404 Not Found.

Resultado observado: Pendente de execução.

Situação: Pendente.

## 16. Atualização de ID inexistente

Requisição: PUT /chamados/9999

Resultado esperado: HTTP 404 Not Found.

Resultado observado: Pendente de execução.

Situação: Pendente.

## 17. Múltiplos erros na mesma requisição

Requisição: POST /chamados

Dados enviados com texto vazio, valor nulo, tipo incorreto, prioridade inválida e campo extra.

Resultado esperado: HTTP 400 Bad Request, com todos os erros identificados.

Resultado observado: Pendente de execução.

Situação: Pendente.

## 18. Verificação de persistência após operações inválidas

Resultado esperado: operações inválidas não devem criar ou alterar registros no banco de dados.

Resultado observado: O cadastro inválido foi recusado nos testes individuais. A conferência geral da lista após as operações inválidas está pendente.

Situação: Pendente.
