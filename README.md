# Multi-Agent Auto-Heal System

A multi-agent prototype system designed to automatically detect, triage, and heal IT incidents. This project leverages **LangGraph** for agent orchestration and **Model Context Protocol (MCP)** for standardized tool exposure, enabling seamless integration between LLMs and external systems like ITSM tools and documentation repositories.

## Features

*   **Multi-Agent Orchestration**: Uses a coordinator-worker pattern to manage complex incident workflows.
*   **Intelligent Routing**: Automatically routes issues to the appropriate specialist agent (Knowledge, Triage, or ITSM) based on the nature of the problem.
*   **RAG Integration**: Retrieval-Augmented Generation (RAG) capabilities to fetch relevant documentation and SOPs for known errors.
*   **Automated Triage**: Performs initial triage on system outages or performance issues.
*   **ITSM Integration**: Automatically creates and updates incidents in an ITSM system (simulated).
*   **MCP Server**: Exposes project tools via the Model Context Protocol, allowing other MCP-compliant clients to interact with the system's capabilities.

## Prerequisites

*   **Python**: Version 3.10 or higher.
*   **OpenAI API Key**: A valid API key for accessing OpenAI's models.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd multi-agent-auto-heal
    ```

2.  **Create and activate a virtual environment (optional but recommended):**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install .
    ```
    For development and testing dependencies:
    ```bash
    pip install ".[test]"
    ```

4.  **Set up environment variables:**
    Create a `.env` file in the root directory and add your OpenAI API key:
    ```env
    OPENAI_API_KEY=your_openai_api_key_here
    ```

## Usage

### Running the Agent Workflow
To execute the main incident resolution flow:

```bash
python main.py
```
This will simulate an incident ("Application error during login"), trigger the agent graph, and output the final state of the resolution process.

### Running the MCP Server
To start the MCP server and expose tools:

```bash
python mcp_server/server.py
```
This starts a FastMCP server named "enterprise-mcp" that listens for MCP connections.

## Project Structure

```text
multi-agent-auto-heal/
├── agents/                 # Agent logic definitions
│   ├── coordinator_agent.py
│   ├── itsm_agent.py
│   ├── knowledge_agent.py
│   └── triage_agent.py
├── graph/                  # LangGraph configuration
│   ├── incident_graph.py   # Graph construction and edge definitions
│   └── state.py            # State schema definition
├── llm/                    # LLM configuration
│   └── llm_factory.py
├── mcp_server/             # Model Context Protocol server
│   ├── server.py           # Server entry point
│   └── tools/              # Tools exposed via MCP
├── rag/                    # RAG implementation
├── tests/                  # Unit tests
├── main.py                 # Entry point for the application
├── pyproject.toml          # Project dependencies and config
└── README.md               # Project documentation
```

## Dependencies

The project relies on the following key libraries:

*   `langgraph`: For building stateful, multi-agent applications.
*   `langchain` & `langchain-openai`: For LLM interactions.
*   `mcp`: For implementing the Model Context Protocol server.
*   `python-dotenv`: For managing environment variables.
*   `pydantic`: For data validation and settings management.

## Architecture

The system follows a **Coordinator-Worker** architecture managed by a state graph.

```mermaid
graph TD
    Start([Start]) --> Coordinator[Coordinator Agent]
    
    Coordinator -- "Issue contains 'error'" --> Knowledge[Knowledge Agent]
    Coordinator -- "Issue contains 'down'" --> Triage[Triage Agent]
    Coordinator -- "Default / After Info Gathered" --> ITSM[ITSM Agent]
    
    Knowledge --> Coordinator
    Triage --> Coordinator
    ITSM --> Coordinator
    
    Coordinator -- "Incident Created" --> End([End])

    subgraph "State Shared Memory"
        State[Incident State: Issue, Next Step, Knowledge, Triage Result, Incident ID]
    end
```

## How it Works

1.  **Initialization**: The process starts with an initial `issue` description in the state.
2.  **Coordinator Assessment**: The `Coordinator Agent` analyzes the state.
    *   If the issue mentions "error", it routes to the `Knowledge Agent` to find SOPs.
    *   If the issue mentions "down", it routes to the `Triage Agent` to check system health.
    *   If knowledge or triage results are present, or for other issues, it routes to the `ITSM Agent`.
    *   If an `incident_id` is already present (meaning the ticket is created), it terminates the flow.
3.  **Worker Execution**:
    *   **Knowledge Agent**: Simulates looking up documentation and updates the state with `knowledge`.
    *   **Triage Agent**: Simulates a system check and updates the state with `triage_result`.
    *   **ITSM Agent**: Simulates creating a ticket and updates the state with an `incident_id`.
4.  **Loop**: Agents return control to the Coordinator, which decides the next step until the incident is resolved (ticket created).

## Key Parameters

The `IncidentState` dictionary tracks the progress of the workflow:

*   `issue` (str): The initial description of the problem.
*   `next` (str): The next agent to execute (determined by the Coordinator).
*   `knowledge` (str): Information retrieved by the Knowledge Agent (e.g., SOPs).
*   `triage_result` (str): Diagnostic information from the Triage Agent.
*   `incident_id` (str): The ID of the created ITSM ticket, indicating successful handling.

## Future Enhancements

*   **Replace mock RAG with LlamaIndex + FAISS**: Implement a real vector database and retrieval system for more accurate documentation search.
*   **Replace ITSM tools with ServiceNow REST**: Integrate with a live ServiceNow instance for real-world incident management.
*   **Add confidence scoring to coordinator**: Enhance the routing logic by adding confidence scores to agent decisions.
*   **Add human-in-the-loop approval node**: Introduce a step requiring human approval before taking critical actions (e.g., restarting services).
*   **Add retry / escalation paths**: Implement robust error handling with retries and escalation to human operators if automated resolution fails.
