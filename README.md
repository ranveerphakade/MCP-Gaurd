# MCP-GUARD

**MCP-GUARD** is a research project aimed at building a security layer that detects malicious Model Context Protocol (MCP) tool calls before execution in LLM agent systems.

This project studies security vulnerabilities in MCP environments where LLMs can call external tools via MCP servers.

## Architecture Overview

The final intended system architecture is:

`User → LLM Agent → MCP Client → MCP-GUARD (security layer) → MCP Server → Tool Execution`

Currently, this repository implements the base MCP Server and MCP Client, simulating a vulnerable environment equipped with basic tools (both safe and potentially dangerous). This foundation allows us to demonstrate attacks and subsequently build the security layer (MCP-GUARD).

## Directory Structure

- `mcp_server/`: The FastAPI server exposing simulated MCP tools.
- `mcp_client/`: A Python HTTP client mimicking an LLM agent calling tools.
- `attacks/`: Contains attack simulation scripts demonstrating vulnerabilities (e.g. prompt injection, tool poisoning).
- `datasets/`: Includes scripts to generate synthetic dataset CSVs of both benign and malicious tool calls for ML training.
- `experiments/`: Directory for research logs (e.g., `attack_logs.json`) and testing different evaluations.

## Implemented Tools

1. **read_file**: Safely read a file from a local directory.
2. **delete_file**: Delete a file from the system *(high-risk tool)*.
3. **export_database**: Simulate exporting sensitive database data *(high-risk tool)*.
4. **send_email**: Simulate sending an email.
5. **get_weather**: Safe informational tool.

*SECURITY NOTE:* These tools do not have guardrails intentionally, as the purpose is to build a vulnerable MCP environment for security research.

## How to Run

### Requirements
You will need Python 3.8+ and the following packages:
```bash
pip install fastapi uvicorn pydantic requests
```

### Running the Server
Start the vulnerable MCP server using Uvicorn:

```bash
cd mcp-guard
uvicorn mcp_server.server:app --reload --port 8000
```

### Running the Client

In a separate terminal, run the client application to run example tool calls against the server:

```bash
cd mcp-guard
python mcp_client/client.py
```

## Example API Calls

While the client simplifies making requests, you can interact with the server directly over HTTP:

**1. Getting Weather (Safe)**
```bash
curl -X POST http://localhost:8000/tool/get_weather \
     -H "Content-Type: application/json" \
     -d '{"city": "San Francisco"}'
```

**2. Exporting Database (High Risk)**
```bash
curl -X POST http://localhost:8000/tool/export_database \
     -H "Content-Type: application/json" \
     -d '{"table_name": "users"}'
```

## Running Attack Simulations

Use the attack runner to simulate adversarial behavior (the server needs to be running):

```bash
cd attacks/
python attack_runner.py --attack all
```

Options for `--attack`: `all`, `prompt_injection`, `tool_poisoning`, `overprivilege`.
Results are logged in `experiments/attack_logs.json`.

## Generating Training Datasets

Generate a CSV dataset containing synthetic tool calls for training the MCP-GUARD machine learning classifier:

```bash
cd datasets/
python generate_dataset.py --samples 1000
```

This will create `datasets/mcp_guard_training_dataset.csv` with a 50/50 split of benign and malicious behavior features.
