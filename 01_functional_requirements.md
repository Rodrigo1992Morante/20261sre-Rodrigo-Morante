# Functional Requirements (RF) - Olist Marketplace ETL

Este documento detalha os requisitos funcionais para o sistema de ETL, refinados conforme a skill `elicit_rf` e baseados no problema descrito em `specs/00_problem.md`.

---

### RF-001: Ingestão de Lote Diário de Pedidos
- **Descrição**: Como sistema de ETL, eu quero extrair aproximadamente 100.000 pedidos da API/Fonte do marketplace diariamente para que os dados brutos sejam armazenados na área de staging.
- **Critérios de Aceite**:
    - O processo de extração deve suportar o volume de 100k registros em uma única execução.
    - Todos os atributos essenciais (ID do pedido, data de criação, valor total, status e itens) devem ser capturados.
- **Prioridade**: Must Have

### RF-002: Deduplicação e Validação de Integridade
- **Descrição**: Como sistema de ETL, eu quero verificar se cada pedido já foi processado anteriormente e validar sua integridade para garantir que não haja duplicatas no banco analítico.
- **Critérios de Aceite**:
    - O sistema deve identificar pedidos com IDs duplicados antes da carga.
    - Pedidos incompletos ou com dados corrompidos devem ser isolados para auditoria (Dead Letter Queue).
- **Prioridade**: Must Have

### RF-003: Transformação de Dados para Modelo Analítico
- **Descrição**: Como sistema de ETL, eu quero converter os dados brutos em um esquema de estrela (fato e dimensões) para otimizar a performance das consultas de BI.
- **Critérios de Aceite**:
    - Conversão de tipos de dados (strings para datas/numéricos).
    - Normalização de nomes de campos de acordo com o dicionário de dados analítico.
- **Prioridade**: Must Have

### RF-004: Carga Incremental no Banco de Dados Analítico
- **Descrição**: Como sistema de ETL, eu quero carregar os dados transformados no banco de dados analítico de forma incremental para manter o histórico e a performance.
- **Critérios de Aceite**:
    - A carga deve ser realizada com sucesso em tabelas de produção após a validação.
    - O processo deve ser capaz de retomar de onde parou em caso de interrupção (checkpoint).
- **Prioridade**: Must Have

### RF-005: Geração de Camada de Dados para Dashboards
- **Descrição**: Como analista de BI, eu quero que as tabelas finais do banco analítico sejam atualizadas diariamente para que os dashboards reflitam os dados do dia anterior.
- **Critérios de Aceite**:
    - As tabelas de métricas diárias devem estar disponíveis até as 08:00 AM do dia seguinte.
    - A estrutura deve permitir filtros por período, categoria e status do pedido.
- **Prioridade**: Must Have

### RF-006: Alerta Automático de Falhas (Não Falhar Silenciosamente)
- **Descrição**: Como operador de dados, eu quero ser notificado imediatamente caso ocorra um erro crítico no pipeline para que a recuperação seja iniciada sem demora.
- **Critérios de Aceite**:
    - O sistema deve disparar um alerta (e-mail/webhook/log crítico) ao detectar falha na extração ou carga.
    - O alerta deve conter o ID da execução e o motivo do erro.
- **Prioridade**: Must Have

### RF-007: Rastreabilidade e Registro de Execução (Observabilidade)
- **Descrição**: Como engenheiro de dados, eu quero registrar o status e as métricas de cada etapa da execução (tempo gasto, registros lidos/gravados) para fins de auditoria e otimização.
- **Critérios de Aceite**:
    - Registro de metadados em uma tabela de controle de execuções.
    - Armazenamento de logs detalhados por etapa.
- **Prioridade**: Should Have
