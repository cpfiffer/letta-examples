# Exa MCP Server Integration with Letta Research Agent

This guide explains how to integrate the Exa MCP server with your Letta research agent to enable web search capabilities.

## Overview

The Exa MCP server provides real-time web search capabilities to your research agent, allowing it to:
- Perform web searches with optimized results
- Research companies and their information
- Extract content from specific URLs
- Search LinkedIn for companies and people
- Conduct deep research on complex topics

## Setup Instructions

### 1. Get an Exa API Key

1. Visit [dashboard.exa.ai/api-keys](https://dashboard.exa.ai/api-keys)
2. Create an account or log in
3. Generate a new API key
4. Copy the API key

### 2. Set Environment Variable

Set your Exa API key as an environment variable:

```bash
export EXA_API_KEY="your-api-key-here"
```

Or add it to your `.bashrc` or `.zshrc` for persistence:

```bash
echo 'export EXA_API_KEY="your-api-key-here"' >> ~/.bashrc
source ~/.bashrc
```

### 3. Run the Research Script

Make sure your Letta server is running, then execute:

```bash
python research.py
```

The script will automatically:
- Connect to the Exa MCP server
- Register the research tools
- Create a research agent with web search capabilities

## Available Exa MCP Tools

Once connected, your research agent will have access to these tools:

| Tool | Description |
|------|-------------|
| `web_search_exa` | Real-time web searches with optimized results and content extraction |
| `company_research` | Comprehensive company research tool that crawls company websites |
| `crawling` | Extracts content from specific URLs (articles, PDFs, web pages) |
| `linkedin_search` | Search LinkedIn for companies and people using Exa AI |
| `deep_researcher_start` | Start AI research for complex questions |
| `deep_researcher_check` | Check research progress and get comprehensive reports |

## Configuration Options

### Remote vs Local MCP Server

The integration supports two connection methods:

#### Remote Server (Default)
Uses Exa's hosted MCP server:
```python
exa_connected = setup_exa_mcp_server()
```

#### Local Server
Runs the MCP server locally using npx:
```python
exa_connected = setup_local_exa_mcp_server()
```

### Custom API Key

You can pass the API key directly to the setup function:

```python
exa_connected = setup_exa_mcp_server(api_key="your-custom-api-key")
```

## Example Usage

### Basic Research Task

```python
# The agent will automatically use Exa MCP tools for web searches
TASK = """
Please research the latest developments in PostgreSQL 16 and its new features.
Include information about performance improvements, new SQL features, and ecosystem updates.
"""
```

### Company Research

```python
TASK = """
Research the company exa.ai and find information about their pricing, 
features, and how they compare to other search APIs.
"""
```

### Deep Research Project

```python
TASK = """
Start a deep research project on the impact of artificial intelligence on healthcare.
Focus on recent developments, challenges, and future prospects.
"""
```

## Troubleshooting

### Connection Issues

1. **API Key Not Set**
   ```
   ⚠️  Warning: No Exa API key provided. Set EXA_API_KEY environment variable
   ```
   Solution: Set the `EXA_API_KEY` environment variable

2. **Connection Failed**
   ```
   ❌ Failed to connect to Exa MCP server
   ```
   Solution: Check your internet connection and API key validity

3. **Letta Server Not Running**
   ```
   Connection refused to localhost:8283
   ```
   Solution: Start your Letta server first

### Performance Tips

1. **Use Deep Researcher for Complex Topics**
   - For comprehensive research, use `deep_researcher_start` and `deep_researcher_check`
   - This provides more thorough analysis than basic web searches

2. **Combine Multiple Tools**
   - Use `company_research` for business information
   - Use `crawling` for specific articles or documents
   - Use `web_search_exa` for general web searches

3. **Monitor Research Progress**
   - The agent tracks progress in the `research_plan` memory block
   - Check the plan to see what steps have been completed

## Example Script

Run the example script to test the integration:

```bash
python exa_research_example.py
```

This will:
- Check your API key setup
- Test the MCP server connection
- List available agents
- Show example research tasks

## Integration with Existing Research Tools

The Exa MCP tools work seamlessly with your existing research tools:

- `create_research_plan` - Creates a research plan that can include web searches
- `reset_research` - Clears research state including web search results
- Memory tools - Store and retrieve web search findings
- `send_message` - Communicate research findings to users

## Security Notes

- Never commit your API key to version control
- Use environment variables for API keys
- The Exa MCP server connection is secure and uses HTTPS
- All web searches are logged for debugging purposes

## Support

For issues with:
- **Exa API**: Contact Exa support at [dashboard.exa.ai](https://dashboard.exa.ai)
- **Letta Integration**: Check the Letta documentation at [docs.letta.com](https://docs.letta.com)
- **MCP Protocol**: Visit the MCP specification at [modelcontextprotocol.io](https://modelcontextprotocol.io) 