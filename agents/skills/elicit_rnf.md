# Skill: Elicit Non-Functional Requirements (elicit_rnf)

## Purpose
This skill provides a rigorous framework for eliciting and documenting Non-Functional Requirements (RNFs) based on the ISO 25010 standard and SRE principles (SLI/SLO).

## Instructions
1.  **Stakeholder & Critical Flow Analysis**: Identify who cares about the system's quality and which paths are vital (e.g., the ETL pipeline execution).
2.  **ISO 25010 Mapping**: Map the system needs to the 8 attributes:
    - Functional Suitability
    - Performance Efficiency
    - Compatibility
    - Usability
    - Reliability
    - Security
    - Maintainability
    - Portability
3.  **Measurability (No Aspirations)**: Every RNF must be measurable. Prohibit vague terms like "reliable" or "fast".
4.  **SLI/SLO Definition**:
    - **SLI (Service Level Indicator)**: The specific metric (e.g., latency, error rate).
    - **SLO (Service Level Objective)**: The target value over a specific window (e.g., < 5 minutes, 99.9%).
5.  **Prioritization**: Use MoSCoW (Must, Should, Could, Won't).
6.  **Measurement Source**: Define where the data comes from (logs, monitoring tools).

## RNF Template
- **ID**: RNF-NN
- **Attribute**: ISO 25010 Category.
- **Requirement**: Concrete description.
- **SLI**: Metric definition.
- **SLO**: Target value + window.
- **Source**: Where to measure.
- **Priority**: MoSCoW.

## Output Structure
The final document (`02_non_functional_requirements.md`) must contain:
1.  Sections for each of the 8 ISO 25010 attributes.
2.  A summary table with: (ID, Attribute, SLI, SLO, Source, Priority).

## Criteria for Acceptance
- All 8 attributes covered.
- Every RNF has a unit and a time window.
- No aspirational language.
