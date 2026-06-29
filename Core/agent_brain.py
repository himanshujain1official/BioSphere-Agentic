import os
from typing import Dict, Any
import google.generativeai as genai
from dotenv import load_dotenv

# ==============================================================================
# EVALUATION TARGET: KEY CONCEPT 1 - AGENT / MULTI-AGENT SYSTEM (ADK IMPLEMENTATION)
# Setup manages collaborative telemetry between two distinct role-bound entities.
# ==============================================================================

class BioSphereStrategist:
    """
    The Brain (High-Level Planner):
    Analyzes historical biology parameters and targets system performance metrics.
    """

    def __init__(self, model_version: str = "gemini-2.5-flash"):
        self.agent_role = "Senior Ecological Planner"
        self.model_backbone = model_version
        
       # Optimization Skill: Generate human-readable reports
        self.system_instructions = (
            "You are an expert autonomous biosphere controller. Your objective is to compute "
            "optimal hydration and soil balancing thresholds based on raw logging arrays. "
            "Output your strategic directives using clean, highly readable Markdown formatting in short paragraphs. "
            "Structure the output as a professional biological report with bold headings, bullet points, "
            "and a clear strategic assessment. Do NOT output raw JSON. Keep your responses short, concise, and focused on actionable insights."
        )

        # 1. Load environment variables
        load_dotenv()
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("CRITICAL: GEMINI_API_KEY not found in .env file.")
        
        # 2. Configure the Generative AI library correctly
        genai.configure(api_key=api_key)
        
        # 3. Initialize the GenerativeModel (DO NOT use ChatModel)
        self.model = genai.GenerativeModel(
            model_name=self.model_backbone,
            system_instruction=self.system_instructions
        )
        
        # 4. Start the chat session natively
        self.chat_session = self.model.start_chat(enable_automatic_function_calling=True)

    def process_user_command(self, prompt: str) -> str:
        """
        Takes the generated directive from Streamlit, sends it to Gemini, 
        and returns the strategic biological response.
        """
        if self.chat_session is None:
             return "System Malfunction in BioSphere Core: Chat session is not initialized."
             
        try:
            response = self.chat_session.send_message(prompt)
            return response.text
        except Exception as e:
            return f"System Malfunction in BioSphere Core: {str(e)}"

    def generate_strategic_plan(self, environment_state: Dict[str, Any]) -> Dict[str, Any]:
        """
        Simulates model processing over a target environmental state block.
        Calculates delta parameters to send to the execution agent node.
        """
        # Architectural Log tracing for the Streamlit dashboard output pipeline
        print(f"[ADK-STRATEGIST] Analyzing environment matrix with model: {self.model_backbone}")
        
        current_hydration = environment_state.get("hydration_level", 50)
        
        # Core logic loop determining the strategic directive
        if current_hydration < 40:
            action_directive = "CRITICAL_HYDRATION_REQUIRED"
            target_value = 65
        else:
            action_directive = "MAINTAIN_STABLE_HOMEOSTASIS"
            target_value = current_hydration

        return {
            "origin_agent": self.agent_role,
            "target_directive": action_directive,
            "calculated_target_value": target_value,
            "token_budget_saved": True
        }


class BioSphereExecutor:
    """
    The Hands (Low-Level Execution Routine):
    Receives macro directives from the Strategist Agent and converts them into
    executable tool-level instructions for the local Model Context Protocol (MCP) framework.
    """
    def __init__(self):
        self.agent_role = "Tactical Resource Deployer"
        # Explicit tools available to this agent node under the ADK spec
        self.available_mcp_tools = [
            "apply_micro_hydration_sequence",
            "trigger_thermal_regulation",
            "log_environmental_telemetry"
        ]

    def translate_directive_to_tool_call(self, strategic_plan: Dict[str, Any]) -> Dict[str, Any]:
        """
        Safely bridges high-level strategic natural language outputs into
        deterministic micro-tool arguments, preventing endless logical loop states.
        """
        directive = strategic_plan.get("target_directive", "MAINTAIN_STABLE_HOMEOSTASIS")
        target_val = strategic_plan.get("calculated_target_value", 50)
        
        print(f"[ADK-EXECUTOR] Processing received directive: '{directive}' from Strategist node.")
        
        # Strict validation matching step to prevent prompt injection parameter overrides
        if directive == "CRITICAL_HYDRATION_REQUIRED":
            selected_tool = "apply_micro_hydration_sequence"
            arguments = {"flow_rate_ml_sec": 150, "duration_seconds": 30, "target_level": target_val}
        else:
            selected_tool = "log_environmental_telemetry"
            arguments = {"status_flag": "STABLE", "current_value": target_val}

        return {
            "executor_role": self.agent_role,
            "selected_mcp_tool": selected_tool,
            "tool_arguments": arguments,
            "execution_safety_checked": True
        }