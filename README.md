# AI Agents with MCP

This project demonstrates two AI agent architectures using the Model Context Protocol (MCP):

- **Local Agent** – Runs an LLM locally (Ollama) and interacts with local tools via MCPHost and FastMCP.
- **Remote Agent** – Demonstrates a remote MCP server and client setup with simulated tools for demonstration purposes.

The goal is to enable LLMs to interact with external tools in a modular and extensible way.

<hr style="border:0; height:1px; background-color:gray; opacity:0.3;">

## Project Structure

ai-agents-mcp/  
├── local-agent/  
│   └── weather/  
│       ├── weather.py  
│       └── config.json  
└── remote-agent/  
    ├── server/  
    │   └── main.py  
    └── client/  
        └── main.py

---

#  Local Agent

## Architecture

User  
↓  
Ollama (LLM with function calling)  
↓  
MCPHost (CLI Host)  
↓  
Local MCP Server (weather tool)  
↓  
National Weather Service API
<hr style="border:0; height:1px; background-color:gray; opacity:0.3;">

## Overview

The local agent:

- Runs an LLM locally via Ollama
- Uses MCPHost as the MCP client/host
- Exposes a weather tool using FastMCP
- Connects to api.weather.gov
- Supports function calling
<hr style="border:0; height:1px; background-color:gray; opacity:0.3;">

### Available Tools

- `get_alerts(state)`
- `get_forecast(latitude, longitude)`

<hr style="border:0; height:1px; background-color:gray; opacity:0.3;">

### Requirements

- Go 1.23+
- MCPHost
- Ollama (with a function-calling model)
- Python + uv

---

# Remote Agent

## Architecture

User  
↓  
LLM (any supported model)  
↓  
Remote Agent Client (connects to MCP server)  
↓  
Remote MCP Server (temperature sensor tool)  
↓  
Simulated Temperature Sensor / External Data
<hr style="border:0; height:1px; background-color:gray; opacity:0.3;">

## Overview

The Remote Agent:

- Runs an LLM locally or remotely
- Uses a client to connect to a remote MCP server
- Exposes a temperature sensor tool via FastMCP
- Retrieves simulated or real external data
- Supports function calling over MCP

<hr style="border:0; height:1px; background-color:gray; opacity:0.3;">

### Available Tools

- `get_temperature()`

<hr style="border:0; height:1px; background-color:gray; opacity:0.3;">

### Requirements


- Python 3.8+  
- LLM model with function calling support  


