# System Architecture - Olist Marketplace ETL

Este documento descreve a arquitetura do sistema de ETL utilizando o framework RM-ODP, considerando as restrições do AWS Academy Learner Lab (sem AWS Glue, sem AWS Redshift).

---

## 1. Enterprise Viewpoint
O objetivo do sistema é automatizar a ingestão e transformação de 100k pedidos diários do Olist para suportar a tomada de decisão via dashboards analíticos, garantindo integridade e conformidade com a LGPD.
- **Stakeholders**: Analistas de BI, Engenheiros de Dados, Operadores de Sistema.
- **Processo Crítico**: Pipeline de ETL diário (Extração -> Transformação -> Carga).

## 2. Information Viewpoint
Define a estrutura dos dados e fluxos de informação.
- **Camada Staging**: Dados brutos em formato JSON/Parquet (RF-001).
- **Camada Trusted**: Dados deduplicados e validados (RF-002, RNF-01).
- **Camada Refined**: Modelo estrela (Fato Pedidos, Dimensões Produto/Vendedor) (RF-003, RF-005).
- **Fluxo de Integridade**: Auditoria de contagem de registros entre camadas (RNF-01, RNF-05).

## 3. Computational Viewpoint
Define os componentes lógicos e suas interfaces.
- **Extractor**: Serviço que consome a API do Marketplace (RF-001).
- **Transformer**: Motor de processamento para limpeza e anonimização de PII (RF-002, RF-003, RNF-07).
- **Loader**: Componente de carga incremental no banco analítico (RF-004, RNF-05).
- **Monitor/Alerter**: Serviço de observabilidade e notificações (RF-006, RF-007, RNF-08).

## 4. Engineering Viewpoint
Mapeamento dos componentes para a infraestrutura distribuída.
- **Orquestração**: Airflow ou Step Functions gerenciando a execução dos jobs (RNF-02, RNF-06).
- **Processamento**: Clusters temporários de EC2 ou instâncias Spot rodando scripts Python/Spark para evitar custos fixos altos.
- **Armazenamento**: Amazon S3 como Data Lake (Bronze/Silver/Gold).
- **Banco Analítico**: PostgreSQL (RDS) otimizado para leitura (substituindo o Redshift devido às restrições).

## 5. Technology Viewpoint
Tecnologias específicas utilizadas.
- **Compute**: AWS EC2 (instâncias t3.medium para processamento).
- **Storage**: AWS S3 (Standard para Staging, Intelligent-Tiering para Histórico).
- **Database**: AWS RDS PostgreSQL (Engine 15+).
- **Language/Library**: Python 3.11, Pandas/PySpark, SQLAlchemy.
- **Observability**: CloudWatch Logs & Metrics (RNF-08).

---

## Mapeamento de Componentes

| Componente | RF Atendidos | RNF Atendidos |
|:---|:---|:---|
| AWS S3 (Data Lake) | RF-001, RF-002 | RNF-01, RNF-05 |
| AWS EC2 (Python/Spark) | RF-003, RF-004 | RNF-02, RNF-07, RNF-09 |
| AWS RDS PostgreSQL | RF-005 | RNF-04, RNF-05 |
| AWS CloudWatch | RF-006, RF-007 | RNF-08 |

---

## Architecture Decision Records (ADRs)

### ADR-001: Uso de RDS PostgreSQL como Banco Analítico
- **Contexto**: Restrição de uso do AWS Redshift e necessidade de um banco para servir dashboards.
- **Decisão**: Utilizar AWS RDS PostgreSQL com otimização de índices e partições por data.
- **Consequência**: Menor custo e complexidade, porém requer gerenciamento manual de performance para grandes volumes históricos se comparado ao Redshift.

### ADR-002: Processamento via EC2 com Scripts Python
- **Contexto**: Restrição de uso do AWS Glue.
- **Decisão**: Executar o processamento ETL em instâncias EC2 orquestradas, utilizando scripts Python (Pandas/PySpark).
- **Consequência**: Maior controle sobre o código e custos, mas exige gestão manual da infraestrutura de compute (escalonamento).

### ADR-003: S3 como Camada de Staging e Persistência
- **Contexto**: Necessidade de resiliência e desacoplamento entre extração e transformação.
- **Decisão**: Armazenar todos os dados brutos e intermediários no S3 antes da carga no RDS.
- **Consequência**: Facilita a recuperação de falhas (RNF-06) e auditoria (RNF-01), com baixo custo de armazenamento.
