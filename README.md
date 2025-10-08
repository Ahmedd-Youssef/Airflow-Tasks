# Airflow-Tasks
This repo contains different tasks using Airflow

## 📋 DAG Index

| DAG | Description |
|-----|-------------|
| [DAG 1](#dag-1) | Welcome message using BashOperator |
| [DAG 2](#dag-2) | Sequential Bash tasks with dependencies |
| [DAG 3](#dag-3) | PythonOperator with custom Python function |
| [DAG 4](#dag-4) | PostgreSQL pipeline with PythonOperator |


---

# DAGs Overview

## DAG 1
A simple DAG that prints Welcome message to Airflow using BashOperator

---

### • Code
![DAG 1](./images/code1.png)

---

### • Graph
![DAG 1](./images/graph1.png)

---

### • Logs
![DAG 1](./images/logs1.png)

---

## DAG 2
This DAG demonstrates sequential task execution using BashOperator, showcasing direct dependencies and workflow control in Airflow.

---

### • Code
![DAG 2](./images/code2.png)

---

### • Graph
![DAG 2](./images/graph2.png)

---

### • Logs
![DAG 2](./images/logs2.png)

---

## DAG 3
This DAG runs a custom Python function using the PythonOperator, showing how to integrate Python code directly into Airflow tasks.

---

### • Code
![DAG 3](./images/code3.png)

---

### • Graph
![DAG 3](./images/graph3.png)

---

### • Logs
![DAG 3](./images/logs3.png)

---

## DAG 4
This DAG builds a PostgreSQL pipeline using PythonOperator to create a table, insert student records, and display the results.

---

### • Code
![DAG 4](./images/code4.png)

---

### • Graph
![DAG 4](./images/graph4.png)

---

### • Logs
![DAG 4](./images/logs4.png)

---

### • All DAGs
![DAGs](./images/AllDags.png)
