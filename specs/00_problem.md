# Problema: ETL de Pedidos do Marketplace

## Contexto

Olist precisa processar ~100 mil pedidos/dia do marketplace, carregar em um banco de dados analítico e gerar dashboards diários.

## Requisitos Funcionais

- Processar ~100 mil pedidos diariamente
- Carregar dados em banco analítico
- Disponibilizar dados para dashboards diários

## Requisitos Não-Funcionais

### Confiabilidade

- **Idempotente**: Execuções repetidas não devem gerar duplicatas
- **Observável**: Logs, métricas e traceability claros
- **Resiliente a falhas parciais**: Capaz de recuperação em caso de falhas durante o processo

### Integridade de Dados

- **Não perder dados**: Todos os pedidos devem ser processados
- **Não duplicar**: Cada pedido deve aparecer apenas uma vez
- **Não falhar silenciosamente**: Erros devem ser visíveis e alertados


