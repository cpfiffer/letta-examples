"""
Letta Research Swarm: Autonomous Financial Intelligence Network
==============================================================

This example demonstrates a research swarm architecture where autonomous AI agents 
collaborate dynamically on financial market research. The swarm adapts task distribution
based on market conditions, expertise requirements, and workload distribution.

Key Concepts:
------------
1. **Swarm Intelligence**: Agents self-organize and coordinate without central control
2. **Dynamic Task Distribution**: Work is distributed based on agent availability and expertise
3. **Emergent Research Patterns**: Complex insights emerge from agent interactions
4. **Collaborative Knowledge Building**: Shared research memory evolves through agent contributions

Architecture:
------------
- Research Swarm: 5+ autonomous research agents with specialized capabilities
  - Market Analyst: Real-time market data analysis and trend identification
  - Fundamental Researcher: Company financials and economic indicator analysis  
  - Technical Analyst: Chart patterns and technical indicator analysis
  - News Sentiment Analyst: News and social media sentiment analysis
  - Risk Assessor: Portfolio risk and volatility analysis
  
- Swarm Coordinator: Facilitates task distribution and knowledge synthesis
- Research Memory: Shared evolving knowledge base updated by all agents

Swarm Behaviors:
---------------
- **Task Broadcasting**: Research requests are broadcast to the swarm
- **Expertise Matching**: Agents bid on tasks based on their specialization
- **Collaborative Analysis**: Multiple agents can work on the same research question
- **Knowledge Synthesis**: Findings are automatically integrated into shared memory
- **Adaptive Learning**: Agent expertise evolves based on research outcomes

Dynamic Workflow:
----------------
1. Research questions are broadcast to the swarm
2. Agents self-select based on expertise and availability  
3. Multiple agents may collaborate on complex research
4. Findings are shared and integrated into collective knowledge
5. New research questions emerge from agent interactions
6. Swarm adapts strategy based on market conditions
"""

from letta_client import Letta
import os
import json
import time
from typing import List, Dict, Any
import random

class ResearchSwarm:
    """Autonomous research swarm for financial intelligence."""
    
    def __init__(self, project_id: str, api_key: str):
        self.client = Letta(token=api_key)
        self.project_id = project_id
        self.agents = {}
        self.swarm_memory = None
        self.task_queue = []
        self.active_research = {}
        
    def initialize_swarm_infrastructure(self):
        """Create shared memory blocks and coordination tools."""
        
        # 1. Create shared research memory (evolving knowledge base)
        self.swarm_memory = self.client.blocks.create(
            project_id=self.project_id,
            label="swarm-research-memory",
            value=json.dumps({
                "market_insights": [],
                "research_patterns": [],
                "emerging_themes": [],
                "agent_expertise_map": {},
                "collaboration_history": [],
                "last_updated": time.time()
            }),
            description="Evolving collective intelligence of the research swarm"
        )
        
        # 2. Create task coordination memory
        self.task_memory = self.client.blocks.create(
            project_id=self.project_id,
            label="swarm-task-coordination",
            value=json.dumps({
                "active_tasks": [],
                "task_assignments": {},
                "expertise_requests": [],
                "collaboration_requests": [],
                "priority_queue": []
            }),
            description="Dynamic task distribution and coordination"
        )
        
        # 3. Create swarm coordination tools
        self.create_swarm_tools()
    
    def create_swarm_tools(self):
        """Create tools for swarm coordination and collaboration."""
        
        # Task broadcasting tool
        broadcast_tool_source = '''
def broadcast_research_task(task_description: str, expertise_needed: list, priority: int = 5) -> dict:
    """Broadcast a research task to the swarm for agent bidding."""
    import json
    import time
    
    task_id = f"task_{int(time.time())}_{hash(task_description) % 10000}"
    
    broadcast = {
        "task_id": task_id,
        "description": task_description,
        "expertise_needed": expertise_needed,
        "priority": priority,
        "status": "open",
        "broadcast_time": time.time(),
        "bids": [],
        "assigned_agents": []
    }
    
    return {
        "task_broadcast": broadcast,
        "message": f"Task {task_id} broadcast to swarm",
        "next_action": "Agents should bid on this task using bid_on_task tool"
    }
        '''
        
        self.broadcast_tool = self.client.tools.create(
            name="broadcast_research_task",
            description="Broadcast research tasks to the swarm",
            source_code=broadcast_tool_source,
            tags=["swarm", "coordination"]
        )
        
        # Bidding tool for agents
        bidding_tool_source = '''
def bid_on_task(task_id: str, agent_name: str, expertise_match: float, availability: float, proposed_approach: str) -> dict:
    """Bid on a research task based on expertise and availability."""
    import time
    
    bid_score = (expertise_match * 0.6) + (availability * 0.4)
    
    bid = {
        "agent_name": agent_name,
        "task_id": task_id,
        "bid_score": bid_score,
        "expertise_match": expertise_match,
        "availability": availability,
        "proposed_approach": proposed_approach,
        "bid_time": time.time()
    }
    
    return {
        "bid_submitted": bid,
        "message": f"{agent_name} bid on task {task_id} with score {bid_score:.2f}"
    }
        '''
        
        self.bidding_tool = self.client.tools.create(
            name="bid_on_task",
            description="Bid on research tasks in the swarm",
            source_code=bidding_tool_source,
            tags=["swarm", "bidding"]
        )
        
        # Knowledge sharing tool
        sharing_tool_source = '''
def share_research_finding(finding: dict, agent_name: str, task_id: str = None, collaboration_request: bool = False) -> dict:
    """Share research findings with the swarm knowledge base."""
    import json
    import time
    
    shared_finding = {
        "finding": finding,
        "contributor": agent_name,
        "task_id": task_id,
        "timestamp": time.time(),
        "collaboration_request": collaboration_request,
        "finding_id": f"finding_{int(time.time())}_{hash(str(finding)) % 10000}"
    }
    
    return {
        "shared_finding": shared_finding,
        "message": f"{agent_name} shared finding to swarm knowledge base",
        "collaboration_requested": collaboration_request
    }
        '''
        
        self.sharing_tool = self.client.tools.create(
            name="share_research_finding",
            description="Share findings with swarm collective intelligence",
            source_code=sharing_tool_source,
            tags=["swarm", "knowledge-sharing"]
        )

    def create_research_agents(self):
        """Create specialized research agents with swarm capabilities."""
        
        agent_configs = [
            {
                "name": "market-analyst",
                "persona": "Real-time market data specialist. I analyze price movements, volume patterns, and market microstructure. I excel at identifying short-term trends and market anomalies.",
                "expertise": ["market-data", "price-action", "volume-analysis", "trend-identification"],
                "specialization": "Real-time market analysis and trend identification"
            },
            {
                "name": "fundamental-researcher", 
                "persona": "Deep fundamental analysis expert. I analyze company financials, economic indicators, and macroeconomic trends. I focus on long-term value and economic cycles.",
                "expertise": ["financial-statements", "economic-indicators", "valuation-models", "sector-analysis"],
                "specialization": "Company financials and economic indicator analysis"
            },
            {
                "name": "technical-analyst",
                "persona": "Chart pattern and technical indicator specialist. I identify support/resistance levels, chart patterns, and use technical indicators to predict price movements.",
                "expertise": ["chart-patterns", "technical-indicators", "support-resistance", "momentum-analysis"],
                "specialization": "Chart patterns and technical indicator analysis"
            },
            {
                "name": "sentiment-analyst",
                "persona": "News and social media sentiment expert. I analyze news flow, social media sentiment, and market psychology to gauge investor sentiment and market mood.",
                "expertise": ["news-analysis", "sentiment-tracking", "social-media", "market-psychology"],
                "specialization": "News and social media sentiment analysis"
            },
            {
                "name": "risk-assessor",
                "persona": "Portfolio risk and volatility specialist. I analyze risk metrics, correlation patterns, and volatility regimes to assess portfolio risk and optimize risk-adjusted returns.",
                "expertise": ["risk-metrics", "volatility-analysis", "correlation-analysis", "portfolio-optimization"],
                "specialization": "Portfolio risk and volatility analysis"
            }
        ]
        
        # Create agents with swarm tools and shared memory
        for config in agent_configs:
            agent = self.client.agents.create(
                project_id=self.project_id,
                name=config["name"],
                memory_blocks=[
                    {"label": "human", "value": "Financial markets researcher working in autonomous swarm"},
                    {"label": "persona", "value": config["persona"]},
                    {"label": "expertise", "value": json.dumps(config["expertise"])},
                    {"label": "specialization", "value": config["specialization"]}
                ],
                block_ids=[self.swarm_memory.id, self.task_memory.id],
                tools=["web_search", "run_code"],
                tags=["swarm-agent", "researcher"] + config["expertise"]
            )
            
            # Attach swarm coordination tools
            for tool in [self.broadcast_tool, self.bidding_tool, self.sharing_tool]:
                self.client.agents.tools.attach(agent_id=agent.id, tool_id=tool.id)
            
            self.agents[config["name"]] = agent
        
        # Create swarm coordinator
        coordinator = self.client.agents.create(
            project_id=self.project_id,
            name="swarm-coordinator",
            memory_blocks=[
                {"label": "human", "value": "Research swarm coordinator overseeing autonomous financial intelligence network"},
                {"label": "persona", "value": "I facilitate swarm coordination, synthesize collective intelligence, and optimize task distribution. I ensure efficient collaboration without central control."},
                {"label": "role", "value": "Swarm coordination and knowledge synthesis"}
            ],
            block_ids=[self.swarm_memory.id, self.task_memory.id],
            tools=["web_search"],
            tags=["coordinator", "synthesis"]
        )
        
        # Attach coordination tools to coordinator
        for tool in [self.broadcast_tool, self.sharing_tool]:
            self.client.agents.tools.attach(agent_id=coordinator.id, tool_id=tool.id)
        
        self.agents["coordinator"] = coordinator

    def initiate_swarm_research(self, research_topic: str):
        """Start autonomous swarm research on a given topic."""
        
        # Coordinator broadcasts initial research task
        coordinator_prompt = f"""
        Initiate swarm research on: {research_topic}
        
        As swarm coordinator:
        1. Broadcast this research topic to the swarm using broadcast_research_task
        2. Break down the research into subtasks that different specialists can handle
        3. Monitor agent bidding and task assignment
        4. Facilitate collaboration between agents as needed
        
        The swarm should self-organize to research this topic comprehensively.
        """
        
        response = self.client.agents.messages.create(
            agent_id=self.agents["coordinator"].id,
            messages=[{"role": "user", "content": coordinator_prompt}]
        )
        
        return response

    def monitor_swarm_activity(self, duration_minutes: int = 30):
        """Monitor swarm research activity and agent interactions."""
        
        print(f"Monitoring swarm activity for {duration_minutes} minutes...")
        
        start_time = time.time()
        end_time = start_time + (duration_minutes * 60)
        
        while time.time() < end_time:
            # Check swarm memory for updates
            swarm_state = self.client.blocks.get(block_id=self.swarm_memory.id)
            task_state = self.client.blocks.get(block_id=self.task_memory.id)
            
            print(f"\nSwarm Status Update ({time.strftime('%H:%M:%S')})")
            print(f"Research Memory: {len(swarm_state.value)} bytes")
            print(f"Task Coordination: {len(task_state.value)} bytes")
            
            # Check recent agent messages
            for agent_name, agent in self.agents.items():
                recent_messages = self.client.agents.messages.list(
                    agent_id=agent.id,
                    limit=5
                )
                if recent_messages:
                    print(f"{agent_name}: {len(recent_messages)} recent messages")
            
            time.sleep(60)  # Check every minute

# Initialize and run the research swarm
if __name__ == "__main__":
    # Setup
    project_id = "your-project-id"
    api_key = os.environ["LETTA_API_KEY"]
    
    # Create research swarm
    swarm = ResearchSwarm(project_id, api_key)
    
    print("Initializing Research Swarm Infrastructure...")
    swarm.initialize_swarm_infrastructure()
    
    print("Creating Autonomous Research Agents...")
    swarm.create_research_agents()
    
    print("Swarm ready for autonomous research!")
    
    # Example: Start research on a topic
    research_topic = "Impact of Federal Reserve policy on cryptocurrency markets"
    print(f"\nInitiating swarm research on: {research_topic}")
    
    initial_response = swarm.initiate_swarm_research(research_topic)
    print(f"Coordinator response: {initial_response}")
    
    # Monitor swarm activity
    print("\nMonitoring swarm autonomous research...")
    swarm.monitor_swarm_activity(duration_minutes=15)