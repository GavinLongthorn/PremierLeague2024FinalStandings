Overview

This project implements an end-to-end data engineering pipeline designed to extract, load, and transform (ELT) football statistics. It leverages Python for API interaction, Docker for containerized database management, and dbt (data build tool) for data modeling and cleaning.

-----------------------------------------------------------------------------------------------------------------------------------------------------------------------

The Remit

The primary objective of this project is to automate the retrieval of Premier League standings from an external API, store that data in a structured PostgreSQL database, and refine it into a clean, queryable format that displays team rankings and points.

-----------------------------------------------------------------------------------------------------------------------------------------------------------------------

The Stack

Language: Python 3.14 (used for API requests and data normalization)

Database: PostgreSQL (deployed via Docker Compose for a consistent local environment)

Data Transformation: dbt (used to transform raw API responses into a clean, production-ready table)

Secret Management: A .env file is used to securely store API keys and database credentials, ensuring they are not exposed in the source code.

-----------------------------------------------------------------------------------------------------------------------------------------------------------------------

How the Pipeline Works
Extraction: The Python script located in the scripts/ directory connects to the API-Football service. It queries the relevant endpoint for the 2024 season standings.

Normalization: During the Python execution, raw JSON responses from the API are parsed and normalized into a format suitable for database ingestion.

Loading: Data is loaded into the PostgreSQL database, which is orchestrated by the docker-compose.yaml file to ensure the database instance is always ready and accessible.

Transformation: Using dbt, the raw data is cleaned and restructured. The final output is a materialized table containing the specific columns: position, team name, and points.

-----------------------------------------------------------------------------------------------------------------------------------------------------------------------

The Structure

models/: Contains the core logic for your transformations. The file stg_pl_standings.sql defines the SQL logic required to clean the data and select the final output columns.

scripts/: Holds PL_API_Raw.py, the core Python script responsible for fetching data and interacting with the database.

docker-compose.yaml: The configuration file used to launch your PostgreSQL container environment quickly.

dbt_project.yml: Defines the project configuration for dbt.

.gitignore: Ensures that sensitive files (like your .env file containing API keys) are never uploaded to GitHub.
