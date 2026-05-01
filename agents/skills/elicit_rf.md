# Skill: Elicit Functional Requirements (elicit_rf)

## Purpose
This skill guides an agent through the process of identifying, clarifying, and documenting functional requirements for a project or feature.

## Instructions
1. **Context Analysis**: Start by reviewing the problem statement (`specs/00_problem.md`) and any existing documentation.
2. **Identification**: Identify specific actions the system must perform (the "what," not the "how").
3. **Clarity & Precision**: Ensure each requirement is:
    - **Atomic**: Covers one single functionality.
    - **Unambiguous**: Clear and easy to understand.
    - **Testable**: Possible to verify through testing.
4. **Stakeholder Alignment**: Frame requirements from the perspective of the users or systems that will interact with the solution.

## Requirement Template
Use the following format for each functional requirement:
- **ID**: RF-XXX
- **Description**: As a [user/system], I want to [action] so that [benefit].
- **Acceptance Criteria**: List specific conditions that must be met for the requirement to be considered fulfilled.
- **Priority**: Must Have / Should Have / Could Have / Won't Have (MoSCoW).

## Execution Steps
1. Read the input problem statement.
2. Draft a list of candidate functional requirements.
3. Review the list for consistency and completeness.
4. Format the final requirements into the target file (e.g., `01_functional_requirements.md`).
