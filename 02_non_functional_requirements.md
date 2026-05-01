# Non-Functional Requirements (RNF) - Olist Marketplace ETL

Este documento define os requisitos de qualidade para o sistema de ETL, estruturados conforme a norma ISO 25010 e princípios de SRE, utilizando a skill `elicit_rnf`.

---

## 1. Adequação Funcional (Functional Suitability)
### RNF-01: Completude de Dados (Integridade)
- **Requisito**: O sistema deve garantir que 100% dos pedidos extraídos da fonte sejam carregados no destino.
- **SLI**: Razão entre (pedidos carregados + pedidos em DLQ) e (pedidos extraídos da fonte).
- **SLO**: 100% em uma janela diária.
- **Fonte**: Logs de auditoria (Source vs Destination count).
- **Prioridade**: Must Have

---

## 2. Eficiência de Performance (Performance Efficiency)
### RNF-02: Tempo de Processamento (Vazão)
- **Requisito**: O pipeline deve processar o lote diário de 100k pedidos dentro da janela operacional.
- **SLI**: Tempo total de execução do pipeline (fim da carga - início da extração).
- **SLO**: < 4 horas em uma janela diária.
- **Fonte**: Metadados de execução do Airflow/Orquestrador.
- **Prioridade**: Must Have

---

## 3. Compatibilidade (Compatibility)
### RNF-03: Coexistência de Esquemas
- **Requisito**: O sistema deve suportar mudanças no esquema da API de origem sem interromper o pipeline para pedidos existentes.
- **SLI**: Taxa de sucesso de execuções após adição de novos campos não obrigatórios na fonte.
- **SLO**: 100% em uma janela de 30 dias.
- **Fonte**: Logs de transformação.
- **Prioridade**: Should Have

---

## 4. Usabilidade (Usability)
### RNF-04: Acessibilidade dos Dashboards
- **Requisito**: Os dados devem ser disponibilizados em formato de visualização compatível com ferramentas de BI padrão mercado.
- **SLI**: Tempo médio de carregamento de um dashboard de resumo diário (cache-cold).
- **SLO**: < 5 segundos em uma janela diária.
- **Fonte**: Telemetria da ferramenta de BI.
- **Prioridade**: Should Have

---

## 5. Confiabilidade (Reliability)
### RNF-05: Idempotência de Execução
- **Requisito**: Execuções repetidas do mesmo lote de dados não devem resultar em duplicidade no banco analítico.
- **SLI**: Quantidade de registros duplicados (mesmo Order ID e Data) inseridos por execução.
- **SLO**: 0 registros em uma janela diária.
- **Fonte**: Query de validação de duplicatas no Data Warehouse.
- **Prioridade**: Must Have

### RNF-06: Recuperabilidade (Resiliência)
- **Requisito**: O sistema deve ser capaz de retomar o processamento a partir do último checkpoint em caso de falha de infraestrutura.
- **SLI**: Tempo de recuperação (RTO) após falha detectada.
- **SLO**: < 30 minutos em uma janela mensal.
- **Fonte**: Logs do orquestrador e alertas de incidente.
- **Prioridade**: Must Have

---

## 6. Segurança (Security)
### RNF-07: Proteção de Dados Sensíveis (LGPD)
- **Requisito**: Dados de identificação pessoal (PII) dos clientes nos pedidos devem ser anonimizados durante a transformação.
- **SLI**: Percentual de campos PII não criptografados/anonimizados no banco analítico de produção.
- **SLO**: 0% em auditoria contínua.
- **Fonte**: Scanner de conformidade de dados.
- **Prioridade**: Must Have

---

## 7. Manutenibilidade (Maintainability)
### RNF-08: Observabilidade e Alerta
- **Requisito**: Falhas no pipeline devem ser notificadas proativamente.
- **SLI**: Tempo para notificação (MTTD - Mean Time to Detect) após falha crítica.
- **SLO**: < 5 minutos em uma janela diária.
- **Fonte**: Sistema de monitoramento (CloudWatch/Prometheus).
- **Prioridade**: Must Have

---

## 8. Portabilidade (Portability)
### RNF-09: Independência de Infraestrutura (Containerização)
- **Requisito**: O código do ETL deve ser executável em qualquer ambiente que suporte Docker.
- **SLI**: Tempo necessário para configurar e rodar o pipeline em um novo nó de worker.
- **SLO**: < 15 minutos (automatizado).
- **Fonte**: Logs de CI/CD e Deployment.
- **Prioridade**: Could Have

---

## Tabela de Resumo dos RNFs

| ID | Atributo | SLI | SLO | Fonte | Prioridade |
|:---|:---|:---|:---|:---|:---|
| RNF-01 | Adequação Funcional | Razão carregados/extraídos | 100% diário | Logs de Auditoria | Must Have |
| RNF-02 | Performance | Tempo total de execução | < 4 horas | Orquestrador | Must Have |
| RNF-03 | Compatibilidade | Taxa de sucesso pós-alteração | 100% (30 dias) | Logs de Transf. | Should Have |
| RNF-04 | Usabilidade | Tempo de carga dashboard | < 5s | BI Telemetry | Should Have |
| RNF-05 | Confiabilidade | Registros duplicados inseridos | 0 registros | DW Validation | Must Have |
| RNF-06 | Confiabilidade | Tempo de recuperação (RTO) | < 30 min | Logs/Alertas | Must Have |
| RNF-07 | Segurança | % PII exposto no DW | 0% | Data Scanner | Must Have |
| RNF-08 | Manutenibilidade | Tempo para detecção (MTTD) | < 5 min | Monitoring System | Must Have |
| RNF-09 | Portabilidade | Tempo de setup de novo worker | < 15 min | CI/CD Logs | Could Have |
