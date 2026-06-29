# Core/skills.py
import math
from typing import List, Dict, Union

# EVALUATION TARGET: Deterministic Ecological Algorithms
# These functions represent the hardcoded logic workflows executed by the BioSphereExecutor

def calculate_biodiversity_index(species_counts: List[int]) -> Dict[str, Union[float, str]]:
    """
    Calculates the Shannon Diversity Index (H') for a given region.
    This provides a deterministic measure of ecosystem health and complexity.
    """
    if not species_counts or sum(species_counts) == 0:
        return {"error": "Invalid data: Species counts cannot be empty or zero.", "index": 0.0}
    
    total_individuals = sum(species_counts)
    shannon_index = 0.0
    
    for count in species_counts:
        if count > 0:
            proportion = count / total_individuals
            shannon_index -= proportion * math.log(proportion)
            
    # Rounding to 4 decimal places for clean data passing
    shannon_index = round(shannon_index, 4)
    
    # Simple threshold logic for agentic interpretation
    health_status = "Stable" if shannon_index > 1.5 else "Vulnerable"
    
    return {
        "shannon_index": shannon_index,
        "ecosystem_status": health_status,
        "total_species_tracked": len(species_counts)
    }

def simulate_logistic_growth(
    initial_population: int, 
    carrying_capacity: int, 
    growth_rate: float, 
    time_steps: int
) -> Dict[str, Union[List[int], int, bool, str]]:
    """
    Simulates population dynamics over time using the Logistic Growth Model.
    Vital for the Strategist Agent to predict future ecological states.
    """
    if initial_population < 0 or carrying_capacity <= 0 or time_steps <= 0:
         return {"error": "Invalid parameters for simulation.", "timeline": []}

    population_timeline = [initial_population]
    current_pop = float(initial_population)
    
    for _ in range(time_steps):
        # Logistic growth formula: P_new = P + r * P * (1 - P/K)
        change = growth_rate * current_pop * (1 - (current_pop / carrying_capacity))
        current_pop += change
        
        # Population cannot drop below 0
        current_pop = max(0.0, current_pop)
        population_timeline.append(int(current_pop))
        
    return {
        "timeline": population_timeline,
        "final_population": population_timeline[-1],
        "reached_capacity": population_timeline[-1] >= (carrying_capacity * 0.95)
    }

# --- Mapping these to the MCP Tools conceptually ---
# `calculate_biodiversity_index` maps to `analyze_sample` or `get_biosphere_data`
# `simulate_logistic_growth` can be exposed as a new tool for predictive modeling.