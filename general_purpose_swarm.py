"""
Letta General Purpose Research Swarm
===================================

A flexible swarm architecture where a primary planning agent decomposes complex tasks
and dynamically creates ephemeral subagents to handle specialized research and execution.

Key Features:
------------
1. **Primary Planning Agent**: Analyzes requests, creates execution plans, and orchestrates subagents
2. **Ephemeral Subagents**: Created on-demand for specific tasks, deleted after completion
3. **Dynamic Task Decomposition**: Complex requests broken into manageable subtasks
4. **Intelligent Agent Selection**: Subagents created with optimal personas and tools for their tasks
5. **Adaptive Orchestration**: Primary agent monitors progress and adjusts plan as needed

Architecture:
------------
- Primary Agent: Master planner and orchestrator
- Ephemeral Subagents: Task-specific agents with specialized capabilities
- Shared Memory: Cross-agent knowledge sharing and coordination
- Dynamic Tool Assignment: Tools attached based on task requirements

Workflow:
---------
1. User submits complex request to primary agent
2. Primary agent analyzes request and creates execution plan
3. Primary agent creates specialized subagents for each subtask
4. Subagents execute their tasks and report findings
5. Primary agent synthesizes results and provides final response
6. Ephemeral subagents are cleaned up after task completion
"""

from letta_client import Letta
import os
import json
import time
from typing import List, Dict, Any, Optional
import uuid

class GeneralPurposeSwarm:
    """Adaptive swarm for general purpose task execution."""
    
    def __init__(self, project_id: str = None, api_key: str = None, base_url: str = None):
        # Support both cloud and self-hosted configurations
        if base_url:
            self.client = Letta(base_url=base_url)
        else:
            self.client = Letta(token=api_key)
        
        self.project_id = project_id
        self.primary_agent = None
        self.active_subagents = {}
        self.shared_memory = None
        self.execution_history = []
        
    def initialize_swarm(self):
        """Initialize swarm infrastructure and primary planning agent."""
        
        # Create shared coordination memory
        create_params = {
            "label": "swarm-coordination",
            "value": json.dumps({
                "active_tasks": [],
                "completed_tasks": [],
                "subagent_reports": [],
                "execution_plan": None,
                "task_dependencies": [],
                "resource_allocation": {},
                "performance_metrics": {}
            }),
            "description": "Swarm coordination and task management hub"
        }
        
        if self.project_id:
            create_params["project_id"] = self.project_id
            
        self.shared_memory = self.client.blocks.create(**create_params)
        
        # Create swarm coordination tools
        self.create_coordination_tools()
        
        # Create primary planning agent
        self.create_primary_agent()
    
    def create_coordination_tools(self):
        """Create tools for swarm coordination and subagent management."""
        
        # Task decomposition tool
        decomposition_tool_source = '''
def decompose_complex_task(user_request: str, context: dict = None) -> dict:
    """
    Analyze a complex request and break it into manageable subtasks.
    
    Args:
        user_request: The complex task or question from the user
        context: Additional context about the request
    
    Returns:
        Detailed execution plan with subtasks
    """
    import json
    import time
    
    # Analyze request complexity and domain
    request_lower = user_request.lower()
    
    # Determine request type and domains
    request_type = "general"
    domains = []
    
    if any(word in request_lower for word in ["research", "analyze", "investigate"]):
        request_type = "research"
        domains.append("research")
    
    if any(word in request_lower for word in ["business", "market", "financial"]):
        domains.append("business")
        
    if any(word in request_lower for word in ["technical", "programming", "code"]):
        domains.append("technical")
        
    if any(word in request_lower for word in ["creative", "write", "design"]):
        domains.append("creative")
    
    # Generate subtasks based on analysis
    subtasks = []
    task_counter = int(time.time())
    
    if request_type == "research":
        subtasks.extend([
            {
                "id": f"research_{task_counter}_1",
                "type": "information_gathering",
                "description": f"Gather comprehensive information about: {user_request}",
                "agent_requirements": ["web_search"],
                "priority": 1,
                "dependencies": [],
                "estimated_duration": "10-15 minutes"
            },
            {
                "id": f"analysis_{task_counter}_2",
                "type": "data_analysis", 
                "description": "Analyze and synthesize gathered information",
                "agent_requirements": ["run_code", "data_analysis"],
                "priority": 2,
                "dependencies": [f"research_{task_counter}_1"],
                "estimated_duration": "15-20 minutes"
            },
            {
                "id": f"synthesis_{task_counter}_3",
                "type": "report_generation",
                "description": "Create comprehensive report with findings and recommendations", 
                "agent_requirements": ["writing", "analysis"],
                "priority": 3,
                "dependencies": [f"analysis_{task_counter}_2"],
                "estimated_duration": "10-15 minutes"
            }
        ])
    else:
        # General task decomposition
        subtasks.append({
            "id": f"general_{task_counter}_1",
            "type": "general_analysis",
            "description": f"Comprehensive analysis of: {user_request}",
            "agent_requirements": ["web_search", "run_code"],
            "priority": 1,
            "dependencies": [],
            "estimated_duration": "15-25 minutes"
        })
    
    execution_plan = {
        "plan_id": f"plan_{task_counter}",
        "original_request": user_request,
        "analysis": {
            "request_type": request_type,
            "domains": domains,
            "complexity_level": min(len(subtasks) + 2, 10),
            "estimated_duration": f"{len(subtasks) * 15}-{len(subtasks) * 25} minutes",
            "resource_requirements": list(set(req for task in subtasks for req in task["agent_requirements"]))
        },
        "subtasks": subtasks,
        "coordination_strategy": "sequential" if len(subtasks) <= 2 else "mixed",
        "success_criteria": "All subtasks completed with high-quality results",
        "created_at": time.time()
    }
    
    return {
        "execution_plan": execution_plan,
        "message": f"Created execution plan with {len(subtasks)} subtasks",
        "next_action": "Create specialized subagents for each subtask"
    }
        '''
        
        self.decomposition_tool = self.client.tools.create(
            name="decompose_complex_task",
            description="Break complex tasks into manageable subtasks",
            source_code=decomposition_tool_source,
            tags=["planning", "coordination"]
        )
        
        # Subagent creation tool  
        subagent_tool_source = '''
def create_specialized_subagent(task_spec: dict) -> dict:
    """
    Design configuration for a specialized ephemeral agent.
    
    Args:
        task_spec: Specification of the task including requirements
    
    Returns:
        Agent creation specifications
    """
    import json
    import time
    
    task_type = task_spec.get('type', 'general')
    description = task_spec.get('description', 'specialized task')
    
    # Create specialized persona based on task type
    persona_map = {
        "information_gathering": "I am a research specialist focused on comprehensive information gathering. I excel at finding relevant, credible sources and extracting key insights from diverse information sources.",
        "data_analysis": "I am a data analysis expert skilled in processing, analyzing, and interpreting information. I can identify patterns, draw insights, and provide evidence-based conclusions.",
        "report_generation": "I am a skilled research writer who creates clear, comprehensive reports. I excel at synthesizing complex information into well-structured, actionable documents.",
        "technical_analysis": "I am a technical expert specializing in analyzing technical systems, code, and implementations. I provide detailed technical insights and recommendations.",
        "creative_analysis": "I am a creative analysis specialist who approaches problems with innovative thinking and creative problem-solving techniques."
    }
    
    persona = persona_map.get(task_type, "I am a specialized agent focused on completing specific tasks with high quality and attention to detail.")
    
    # Determine optimal capabilities
    capability_requirements = task_spec.get('agent_requirements', ['web_search'])
    
    agent_config = {
        "name": f"{task_type.replace('_', '-')}-agent-{int(time.time())}",
        "persona": persona,
        "task_focus": task_type,
        "capabilities": capability_requirements,
        "task_description": description,
        "priority": task_spec.get('priority', 5),
        "dependencies": task_spec.get('dependencies', []),
        "success_criteria": f"Successfully complete: {description}",
        "ephemeral": True,
        "created_for_task": task_spec.get('id')
    }
    
    return {
        "agent_config": agent_config,
        "message": f"Configuration ready for {agent_config['name']}",
        "task_id": task_spec.get('id'),
        "ready_to_create": True
    }
        '''
        
        self.subagent_tool = self.client.tools.create(
            name="create_specialized_subagent", 
            description="Design ephemeral agents for specific tasks",
            source_code=subagent_tool_source,
            tags=["agent-creation", "coordination"]
        )
        
        # Result synthesis tool
        synthesis_tool_source = '''
def synthesize_subagent_results(subagent_reports: list, original_request: str) -> dict:
    """
    Synthesize results from multiple subagents into a coherent response.
    
    Args:
        subagent_reports: List of reports from completed subagents  
        original_request: Original user request for context
    
    Returns:
        Synthesized final response
    """
    import json
    import time
    
    # Process and organize findings
    all_findings = []
    evidence_base = []
    key_insights = []
    
    for i, report in enumerate(subagent_reports):
        if isinstance(report, dict):
            # Extract findings from structured reports
            findings = report.get('findings', report.get('key_findings', []))
            if isinstance(findings, list):
                all_findings.extend(findings)
            else:
                all_findings.append(str(findings))
            
            # Extract evidence
            evidence = report.get('evidence', report.get('sources', []))
            if isinstance(evidence, list):
                evidence_base.extend(evidence)
            else:
                evidence_base.append(str(evidence))
        else:
            # Handle string reports
            all_findings.append(f"Agent {i+1} findings: {str(report)}")
    
    # Create comprehensive synthesis
    synthesized_response = {
        "executive_summary": f"Comprehensive analysis of: {original_request}",
        "methodology": f"Multi-agent analysis using {len(subagent_reports)} specialized research agents",
        "key_findings": all_findings[:10] if len(all_findings) > 10 else all_findings,  # Top 10 findings
        "supporting_evidence": evidence_base[:15] if len(evidence_base) > 15 else evidence_base,
        "confidence_level": "high" if len(subagent_reports) >= 2 else "medium",
        "agent_contributions": len(subagent_reports),
        "analysis_depth": "comprehensive" if len(all_findings) > 5 else "focused",
        "timestamp": time.time(),
        "recommendations": [
            "Further research may be beneficial for deeper insights",
            "Consider implementing findings based on evidence strength",
            "Monitor developments in this area for updates"
        ]
    }
    
    return {
        "final_response": synthesized_response,
        "synthesis_quality": "high",
        "total_findings": len(all_findings),
        "evidence_sources": len(evidence_base),
        "message": f"Successfully synthesized results from {len(subagent_reports)} specialized agents"
    }
        '''
        
        self.synthesis_tool = self.client.tools.create(
            name="synthesize_subagent_results",
            description="Synthesize results from multiple subagents", 
            source_code=synthesis_tool_source,
            tags=["synthesis", "coordination"]
        )
    
    def create_primary_agent(self):
        """Create the primary planning and orchestration agent."""
        
        agent_params = {
            "name": "swarm-primary-planner",
            "memory_blocks": [
                {
                    "label": "human", 
                    "value": "User seeking comprehensive analysis and task execution through intelligent swarm coordination"
                },
                {
                    "label": "persona", 
                    "value": "I am the primary planning agent of a general-purpose research swarm. I excel at breaking down complex requests into manageable subtasks, creating specialized ephemeral agents, and orchestrating their collaboration to deliver comprehensive results. I think strategically about task decomposition, resource allocation, and result synthesis."
                },
                {
                    "label": "capabilities",
                    "value": json.dumps([
                        "Complex task analysis and decomposition",
                        "Strategic planning and coordination", 
                        "Ephemeral agent creation and management",
                        "Progress monitoring and adaptive replanning",
                        "Result synthesis and quality assurance"
                    ])
                },
                {
                    "label": "workflow",
                    "value": "1. Analyze user request\n2. Use decompose_complex_task to create execution plan\n3. Use create_specialized_subagent for each subtask\n4. Coordinate subagent execution\n5. Use synthesize_subagent_results for final response"
                }
            ],
            "block_ids": [self.shared_memory.id],
            "tools": ["web_search", "run_code"],
            "tags": ["primary-agent", "planner", "orchestrator"]
        }
        
        if self.project_id:
            agent_params["project_id"] = self.project_id
            
        self.primary_agent = self.client.agents.create(**agent_params)
        
        # Attach coordination tools
        coordination_tools = [
            self.decomposition_tool,
            self.subagent_tool,
            self.synthesis_tool
        ]
        
        for tool in coordination_tools:
            self.client.agents.tools.attach(
                agent_id=self.primary_agent.id,
                tool_id=tool.id
            )
    
    def create_ephemeral_subagent(self, agent_config: dict) -> dict:
        """Create an ephemeral subagent based on configuration."""
        
        # Determine tools based on capabilities
        required_tools = ["web_search"]  # Base tool
        
        capabilities = agent_config.get("capabilities", [])
        if "run_code" in capabilities or "data_analysis" in capabilities:
            required_tools.append("run_code")
        
        # Create subagent
        subagent_params = {
            "name": agent_config["name"],
            "memory_blocks": [
                {
                    "label": "human",
                    "value": f"Specialized task: {agent_config.get('task_description', 'General task')}"
                },
                {
                    "label": "persona", 
                    "value": agent_config["persona"]
                },
                {
                    "label": "task_focus",
                    "value": agent_config.get("task_focus", "general")
                },
                {
                    "label": "success_criteria",
                    "value": agent_config.get("success_criteria", "Complete assigned task with high quality")
                }
            ],
            "block_ids": [self.shared_memory.id],
            "tools": required_tools,
            "tags": ["ephemeral", "subagent", agent_config.get("task_focus", "general")]
        }
        
        if self.project_id:
            subagent_params["project_id"] = self.project_id
            
        subagent = self.client.agents.create(**subagent_params)
        
        # Track the ephemeral agent
        self.active_subagents[subagent.id] = {
            "agent": subagent,
            "config": agent_config,
            "created_at": time.time(),
            "status": "active"
        }
        
        return subagent
    
    def execute_complex_request(self, user_request: str) -> dict:
        """Execute a complex user request using the swarm."""
        
        print(f"Swarm executing: {user_request}")
        
        # Submit to primary planning agent
        primary_prompt = f"""
        COMPLEX REQUEST: {user_request}
        
        As the primary planning agent, please orchestrate this request:
        
        1. First, use decompose_complex_task to analyze this request and create an execution plan
        2. For each subtask in the plan, use create_specialized_subagent to design the optimal agent
        3. Coordinate the overall execution strategy
        4. Plan how you'll synthesize results when subagents complete their work
        
        Begin by decomposing this complex request into manageable subtasks.
        """
        
        response = self.client.agents.messages.create(
            agent_id=self.primary_agent.id,
            messages=[{"role": "user", "content": primary_prompt}]
        )
        
        return {
            "request": user_request,
            "primary_response": response,
            "swarm_initiated": True,
            "timestamp": time.time()
        }
    
    def get_swarm_status(self) -> dict:
        """Get current swarm status."""
        
        return {
            "primary_agent": {
                "id": self.primary_agent.id if self.primary_agent else None,
                "name": self.primary_agent.name if self.primary_agent else None
            },
            "active_subagents": len(self.active_subagents),
            "subagent_details": [
                {
                    "id": agent_id,
                    "name": info["agent"].name,
                    "task_focus": info["config"].get("task_focus", "unknown"),
                    "status": info.get("status", "unknown"),
                    "age_seconds": time.time() - info["created_at"]
                }
                for agent_id, info in self.active_subagents.items()
            ],
            "coordination_tools": 3,
            "shared_memory_active": self.shared_memory is not None
        }
    
    def cleanup_completed_subagents(self):
        """Clean up ephemeral subagents that have completed their tasks."""
        
        cleaned_up = []
        
        for agent_id, agent_info in list(self.active_subagents.items()):
            # Simple cleanup logic - in practice would check completion status
            age_hours = (time.time() - agent_info["created_at"]) / 3600
            
            if age_hours > 1:  # Clean up agents older than 1 hour
                try:
                    self.client.agents.delete(agent_id=agent_id)
                    cleaned_up.append(agent_id)
                    del self.active_subagents[agent_id]
                except Exception as e:
                    print(f"Error cleaning up agent {agent_id}: {e}")
        
        return cleaned_up

# Example usage
if __name__ == "__main__":
    # Configuration - supports both cloud and self-hosted
    project_id = None  # Set if using cloud version
    api_key = os.environ.get("LETTA_API_KEY")  # For cloud
    base_url = "http://localhost:8283"  # For self-hosted
    
    # Create swarm (will use base_url if no api_key provided)
    if api_key:
        swarm = GeneralPurposeSwarm(project_id=project_id, api_key=api_key)
    else:
        swarm = GeneralPurposeSwarm(base_url=base_url)
    
    print("Initializing General Purpose Research Swarm...")
    swarm.initialize_swarm()
    
    print(f"Swarm ready! Primary agent: {swarm.primary_agent.name}")
    print(f"Swarm status: {swarm.get_swarm_status()}")
    
    # Example complex requests
    example_requests = [
        "Analyze the current trends in renewable energy technology and their economic impact",
        "Research the latest developments in artificial intelligence safety and provide policy recommendations", 
        "Create a comprehensive overview of remote work productivity tools and best practices",
        "Investigate emerging cybersecurity threats and defense strategies for small businesses"
    ]
    
    # Execute example request
    sample_request = example_requests[0]
    print(f"\nExecuting: {sample_request}")
    
    result = swarm.execute_complex_request(sample_request)
    print(f"Primary agent response initiated...")
    
    # Show final status
    time.sleep(2)  # Brief pause
    final_status = swarm.get_swarm_status()
    print(f"Final swarm status: {final_status}")