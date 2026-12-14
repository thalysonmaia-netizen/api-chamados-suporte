# TESTES – Semana 04
## API de Chamados com SQLite

**Projeto:** API de Chamados de Suporte  
**Tecnologia:** Python, Flask e SQLite

### 1. Testes funcionais

| Teste | Resultado esperado | Resultado obtido |
|---|---|---|
| POST `/chamados` | 201 – Chamado criado | Pendente de execução |
| GET `/chamados` | 200 – Lista de chamados | Pendente de execução |
| GET `/chamados/<id>` existente | 200 – Chamado encontrado | Pendente de execução |
| GET `/chamados/<id>` inexistente | 404 – Chamado não encontrado | Pendente de execução |
| PUT `/chamados/<id>` existente | 200 – Chamado atualizado | Pendente de execução |
| PUT `/chamados/<id>` inexistente | 404 – Chamado não encontrado | Pendente de execução |
| DELETE `/chamados/<id>` existente | 204 – Chamado removido | Pendente de execução |
| DELETE `/chamados/<id>` inexistente | 404 – Chamado não encontrado | Pendente de execução |
| POST com dados inválidos | 400 – Dados inválidos | Pendente de execução |
| GET `/chamados` sem registros | 200 – Lista vazia `[]` | Pendente de execução |

### 2. Testes de persistência

| Teste | Resultado esperado | Resultado obtido |
|---|---|---|
| Criar chamado e reiniciar a API | Chamado continua armazenado | Pendente de execução |
| Atualizar chamado e reiniciar a API | Alterações permanecem salvas | Pendente de execução |
| Excluir chamado e reiniciar a API | Chamado continua inexistente | Pendente de execução |
| Alterar um chamado | Outros chamados permanecem inalterados | Pendente de execução |
| Executar novamente a inicialização do banco | Dados existentes são preservados | Pendente de execução |

### 3. Considerações finais

Os testes funcionais e de persistência deverão ser executados para verificar o funcionamento da API com SQLite, incluindo operações de criação, consulta, atualização e exclusão.

Os resultados finais serão registrados após a execução e a conferência de cada operação.