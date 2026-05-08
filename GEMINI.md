# GEMINI.md

## Project Overview
This project is dedicated to the design and implementation of an ETL (Extract, Transform, Load) system for Olist marketplace orders. The primary objective is to process approximately 100,000 orders daily, load this data into an analytical database, and facilitate the generation of daily dashboards.

The project emphasizes high reliability (idempotency, observability, resilience) and strict data integrity (no data loss, no duplicates, clear error reporting).

## Directory Overview
The current workspace is in its initial planning and specification phase. It serves as a centralized location for project requirements and development artifacts.

## Key Files
- **`specs/00_problem.md`**: The core specification document detailing the marketplace ETL problem, functional requirements, and non-functional requirements (Reliability and Data Integrity).
- **`teste`**: Contains the command to install the Gemini CLI (`npm install -g @google/gemini-cli`), likely used as a reference for setting up the environment.
- **`aula `**: An empty file, possibly a placeholder for future class-related notes or materials.

## Usage
Currently, the directory is used to store and manage the project's specifications. As the project progresses, it will house the implementation code, configuration files, and documentation necessary to fulfill the ETL requirements.

### Future Roadmap
- [x] Define the technical architecture (source, staging, destination) and set up local environment (Docker Compose).
- [x] Implement data extraction, transformation (Bronze to Silver), and load (Silver to Gold) logic.
- [x] Set up the analytical database schema (DDL).
- [x] Implement logging, monitoring, and error handling.
- [x] Verify idempotency and data integrity through testing.
