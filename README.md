# langchain-mcp-agent (LangChain + MCP)

This project demonstrates a multi-tool AI agent built using LangChain and Model Context Protocol (MCP).

The agent dynamically selects and invokes tools such as math operations and weather queries using MCP tool servers over stdio communication.

## 🚀 Features
- Math tool (addition, multiplication)
- Weather tool (MCP server)
- Multi-server MCP integration
- LLM-based tool selection (Groq - LLaMA 3.1)

## 🧠 Tech Stack
- Python
- LangChain
- MCP (Model Context Protocol)
- Groq API
- AsyncIO

## ⚙️ How it works
User query → Agent → Tool selection → MCP client → Tool server → Response

## 💡 Highlights
- Demonstrates tool-based AI architecture
- Uses stdio transport for efficient local communication
- Implements multi-server MCP integration

## 👩‍💻 Author
Rutuja Pawar