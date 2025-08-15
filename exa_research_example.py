#!/usr/bin/env python3
"""
Example script demonstrating how to use the Exa MCP server with the research agent.
This script shows how to set up the Exa MCP server and run a research task.
"""

import os
import sys
from research import setup_exa_mcp_server, client

def main():
    """
    Main function to demonstrate Exa MCP server usage with research agent.
    """
    print("🔍 Exa MCP Research Agent Example")
    print("=" * 50)
    
    # Check if Exa API key is available
    exa_api_key = os.getenv("EXA_API_KEY")
    if not exa_api_key:
        print("❌ Error: EXA_API_KEY environment variable not set")
        print("   Please set your Exa API key:")
        print("   export EXA_API_KEY='your-api-key-here'")
        print("   Get your API key from: https://dashboard.exa.ai/api-keys")
        sys.exit(1)
    
    # Connect to Exa MCP server
    print("🔌 Setting up Exa MCP server connection...")
    exa_connected = setup_exa_mcp_server(exa_api_key)
    
    if not exa_connected:
        print("❌ Failed to connect to Exa MCP server. Exiting.")
        sys.exit(1)
    
    print("✅ Exa MCP server connected successfully!")
    
    # List available agents
    print("\n📋 Available agents:")
    agents = client.agents.list()
    for agent in agents.data:
        print(f"  - {agent.name} (ID: {agent.id})")
    
    # Example research tasks
    research_tasks = [
        "Research the latest developments in PostgreSQL 16 and its new features",
        "Investigate the PostgreSQL ecosystem including popular extensions and tools",
        "Find information about PostgreSQL performance optimization techniques",
        "Research PostgreSQL cloud hosting options and their features"
    ]
    
    print("\n🎯 Example research tasks you can run:")
    for i, task in enumerate(research_tasks, 1):
        print(f"  {i}. {task}")
    
    print("\n💡 To run a research task:")
    print("   1. Make sure your Letta server is running")
    print("   2. Set your EXA_API_KEY environment variable")
    print("   3. Run: python research.py")
    print("   4. The agent will use Exa MCP tools for web search capabilities")
    
    print("\n🔧 Available Exa MCP tools:")
    exa_tools = [
        "web_search_exa - Real-time web searches with optimized results",
        "company_research - Comprehensive company research tool",
        "crawling - Extract content from specific URLs",
        "linkedin_search - Search LinkedIn for companies and people",
        "deep_researcher_start - Start AI research for complex questions",
        "deep_researcher_check - Check research progress and get results"
    ]
    
    for tool in exa_tools:
        print(f"  - {tool}")

if __name__ == "__main__":
    main() 