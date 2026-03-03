# Semantic Corporate Reasoning Demo

This is a project to demonstrate how to bridge a traditional **Relational Database (SQLite)** with a **Semantic Ontology (OWL/Turtle)** to perform automated inference.

## The Problem
Standard databases cannot "reason" through indirect relationships without complex, manual SQL joins. 

## The Semantic Solution
By using an **OWL Ontology**, we define a logical rule: 
> *If an Employee works in a Department, and that Department manages a Project, the Employee is automatically a Project Participant.*

The **HermiT Reasoner** discovers these relationships automatically, even though they are never explicitly stored in the database.

## Project Structure
- `corporate_model.ttl`: The Ontology (Logic Layer)
- `corporate.db`: The SQLite Database (Data Layer)
- `bridge.py`: The Python script using **Owlready2** to connect the two.
- `.devcontainer/`: Docker configuration to handle Java (JRE) and Python dependencies.

## Setup & Usage
1. **Open in VS Code:** Use the "Dev Containers" extension to reopen the folder in a container.
2. **Initialize Data:** Run your database creation script (e.g., `python setup_db.py`).
3. **Run Reasoning:** Execute `python bridge.py`.

### Expected Output
The system will identify **Alice** as a `ProjectParticipant` because she belongs to the AI Research department, which manages Project Alpha—despite no record existing in the DB linking Alice to the project directly.