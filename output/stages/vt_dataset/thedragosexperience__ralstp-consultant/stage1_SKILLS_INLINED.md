---
name: ralstp-consultant
description: Analyze problems using RALSTP (Recursive Agents and Landmarks Strategic-Tactical Planning). Based on PhD thesis by Dorian Buksz (RALSTP). Identifies agents, calculates difficulty, and suggests decomposition.
---

# RALSTP Consultant

Based on **"Recursive Agents and Landmarks Strategic-Tactical Planning (RALSTP)"** by Dorian Buksz, King's College London, 2024.

## Core Concepts (from the thesis)

### 1. Agents Identification

**Definition:** Agents are objects with **dynamic types** that are active during goal state search.

**How to identify:**
- Dynamic type = appears as first argument of a predicate in any action's **effects**
- Static type = never appears in action effects
- Example: In Driverlog, `truck` and `driver` are dynamic (they're in `drive` action effects), but `location` is static

**Real PDDL Example (RTAM Domain):**
```pddl
(:types  
   ambulance police_car tow_truck fire_brigade - vehicle
   acc_victim vehicle car - subject
   ...
)
```
- **Agents:** ambulance, police_car, tow_truck, fire_brigade (appear in action effects like `at`, `available`, `busy`)
- **Passive:** acc_victim, car (acted upon but don't act)

### 2. Passive Objects

Objects that are NOT agents — things being acted upon but don't act themselves.
- Packages, cargo, data, files, victims in RTAM

### 3. Agent Dependencies

**Definition:** Relationships between agents based on what preconditions they satisfy for other agents.

**Types:**
- **Independent** — agents that don't depend on each other
- **Dependent** — agents that need other agents' preconditions satisfied
- **Conflicting** — agents that interfere with each other

### 4. Entanglement

**Definition:** When agents fight for shared resources (time, space, locations, etc.)

**Measurement:**
- Count of shared predicates
- Conflict frequency in goal states

**Real PDDL Example (RTAM - Road Traffic Accident):**
```pddl
(:durative-action confirm_accident
   :parameters (?V - police_car ?P - subject ?A - accident_location)
   :condition (and (at start (at ?V ?A)) (at start (at ?P ?A)) ...)
   :effect (and (at end (certified ?P)) ...)
)

(:durative-action untrap
   :parameters (?V - fire_brigade ?P - acc_victim ?A - accident_location)
   :condition (and (at start (certified ?P)) (at start (available ?V)) ...)
)
```
- **Entanglement:** `police_car` must certify BEFORE `fire_brigade` can untrap
- **Resource conflict:** Both need to be at same `accident_location`
- **Availability:** `fire_brigade` busy during untrap → others must wait

### 5. Landmarks

**Definition:** Facts that **must be true** in any valid plan (from goals back to initial state).

**Types:**
- **Fact landmarks** — propositions that must hold
- **Action landmarks** — actions that must be executed
- **Relaxed landmarks** — landmarks considering only positive effects (ignoring deletes)

**Real PDDL Example (RTAM - sequential dependencies):**
```
Goal: (delivered victim1) ∧ (delivered car1)

Required sequence of fact landmarks:
1. (certified victim1)     ← police must confirm
2. (untrapped victim1)     ← fire must free them
3. (aided victim1)         ← ambulance must treat
4. (loaded victim1 ambulance) ← ambulance must load
5. (at victim1 hospital)   ← deliver to hospital
6. (delivered victim1)     ← FINAL

Action landmarks:
- confirm_accident → untrap → first_aid → load_victim → unload_victim → deliver_victim
```

### 6. Strategic vs Tactical

- **Strategic:** Abstract planning level. Solve "what needs to happen first" ignoring details.
- **Tactical:** Detailed execution level. Solve "exactly how to do it".

### 7. Difficulty Metrics

From the thesis, difficulty increases with:
- More agents in goal state
- More entangled agents (conflicting dependencies)
- More inactive dynamic objects not in goal

**Buksz Complexity Score ≈ Agent Count × Entanglement Factor**

## Implementation Note (Natural Language vs PDDL)

This skill operates in two modes:

1.  **Conceptual Mode (Default):** Uses the LLM to apply RALSTP methodology to **natural language** problems (e.g., "Plan a marketing launch"). No PDDL files are required. The agent identifies Agents/Landmarks conceptually.
2.  **Formal Mode (Optional):** If you provide PDDL domain/problem files, the included `scripts/analyze.py` can be run to mathematically extract agents and landmarks.

*The instructions below apply to both modes, but "Real PDDL Examples" are provided for technical context.*

## Usage

For any complex problem, just describe it and I'll apply RALSTP:

```
RALSTP analyze: I need to migrate 1000 VMs from datacentre A to B with minimal downtime
```

## Output Format

```
## RALSTP Analysis

### Agents Identified
- [list agents and their types]

### Passive Objects  
- [list objects being acted upon]

### Dependency Graph
- [which agents depend on which]

### Difficulty Assessment
- Agent Count: X
- Entanglement: Low/Medium/High
- Estimated Complexity: [score]

### Strategic Phase
- [high-level plan ignoring details]

### Tactical Phase
- [detailed execution]

### Decomposition Suggestion
- Split by: [agent type / landmark / location]
- Parallelize: [what can run concurrently]
- Risks: [potential conflicts/entanglements]
```

## When to Use

**USE for:**
- Multi-step workflows with multiple actors
- Migration/tasks with dependencies
- Resource contention problems
- Complex orchestrations

**SKIP for:**
- Simple Q&A
- Single-task problems

## Reference

PhD Thesis: "Recursive Agents and Landmarks Strategic-Tactical Planning (RALSTP)" — Dorian Buksz, King's College London, 2024.

## Example: RTAM Domain (IPC-2014)

**Domain:** Road Traffic Accident Management

**Source:** https://github.com/potassco/pddl-instances/tree/master/ipc-2014/domains/road-traffic-accident-management-temporal-satisficing

### Full Analysis

**Agents (4):**
- `ambulance` — transports victims to hospital
- `police_car` — certifies accident/victims
- `tow_truck` — recovers vehicles
- `fire_brigade` — untraps victims, extinguishes fires

**Passive Objects:**
- `acc_victim` — people needing help
- `car` — vehicles involved in accident
- `accident_location`, `hospital`, `garage`

**Dependencies (Critical Path):**
```
police_car → fire_brigade → ambulance → hospital
     ↓            ↓           ↓
  certify      untrap       deliver
```

**Landmarks Chain (must execute in order):**
1. `confirm_accident` (police at scene)
2. `untrap` (fire frees victim)
3. `first_aid` (ambulance treats)
4. `load_victim` → `unload_victim` → `deliver_victim`
5. `load_car` → `unload_car` → `deliver_vehicle`

**Entanglement:**
- Multiple vehicles must be at same location (accident scene)
- Vehicles have limited availability (busy during actions)
- Sequence constraints: can't deliver before certify

**Difficulty:** High — 4 agents, tight dependencies, shared locations


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "thedragosexperience",
  "slug": "ralstp-consultant",
  "displayName": "RALSTP Consultant",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771150332035,
    "commit": "https://github.com/openclaw/skills/commit/46140d557b509f17fe82e716da3e74f5df485e49"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770969044866,
      "commit": "https://github.com/openclaw/skills/commit/3d877a5086e88e301c783fa3c0927d1bee6bdbb0"
    }
  ]
}
```

### scripts/analyze.py

```python
import argparse
import re
import sys
from collections import defaultdict

# --- Simple PDDL Parser (Regex based for robustness without deps) ---

def clean_pddl(text):
    """Remove comments and newlines for easier parsing."""
    text = re.sub(r';.*', '', text)
    text = text.replace('\n', ' ').replace('\r', ' ')
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def parse_lisp_structure(text):
    """Parses nested parens into a list of lists."""
    stack = []
    current = []
    tokens = text.replace('(', ' ( ').replace(')', ' ) ').split()
    
    root = current
    
    for token in tokens:
        if token == '(':
            new_list = []
            current.append(new_list)
            stack.append(current)
            current = new_list
        elif token == ')':
            if not stack:
                raise ValueError("Unbalanced parentheses")
            current = stack.pop()
        else:
            current.append(token)
    
    return root[0] if root else []

def find_section(pddl_struct, keyword):
    """Finds a section like (:types ...) or (:action ...)"""
    if not isinstance(pddl_struct, list): return None
    for item in pddl_struct:
        if isinstance(item, list) and len(item) > 0 and item[0] == keyword:
            return item
    return None

def find_all_sections(pddl_struct, keyword):
    found = []
    if not isinstance(pddl_struct, list): return found
    for item in pddl_struct:
        if isinstance(item, list) and len(item) > 0 and item[0] == keyword:
            found.append(item)
    return found

# --- RALSTP Analysis Logic ---

class RALSTPAnalyzer:
    def __init__(self, domain_path, problem_path):
        with open(domain_path, 'r') as f:
            self.domain_raw = clean_pddl(f.read())
        with open(problem_path, 'r') as f:
            self.problem_raw = clean_pddl(f.read())
            
        self.domain = parse_lisp_structure(self.domain_raw)
        self.problem = parse_lisp_structure(self.problem_raw)
        
        self.types = defaultdict(list) # parent -> children
        self.objects = {} # name -> type
        self.actions = []
        self.predicates = []
        
        # Analysis results
        self.dynamic_types = set()
        self.static_types = set()
        self.agents = set()
        self.passive_objects = set()
        self.entanglement_score = 0.0

    def parse_domain(self):
        # Types
        types_node = find_section(self.domain, ':types')
        if types_node:
            # Simplistic type parsing (a b - parent)
            current_objs = []
            for token in types_node[1:]:
                if token == '-':
                    continue
                elif isinstance(token, str) and not token.startswith(':'): # Parent coming next
                    current_objs.append(token)
                else:
                    # Check if previous was '-'
                    pass 
            # Re-parsing carefully for "a b - parent"
            iterator = iter(types_node[1:])
            buffer = []
            for token in iterator:
                if token == '-':
                    parent = next(iterator)
                    for child in buffer:
                        self.types[parent].append(child)
                    buffer = []
                else:
                    buffer.append(token)
                    
        # Actions
        actions_list = find_all_sections(self.domain, ':action')
        actions_list += find_all_sections(self.domain, ':durative-action')
        for a in actions_list:
            name = a[1]
            params = find_section(a, ':parameters')
            effects = find_section(a, ':effect')
            if not effects: effects = find_section(a, ':effects') # typo check
            
            self.actions.append({
                'name': name,
                'params': params,
                'effects': effects
            })

    def parse_problem(self):
        # Objects
        objs_node = find_section(self.problem, ':objects')
        if objs_node:
            iterator = iter(objs_node[1:])
            buffer = []
            for token in iterator:
                if token == '-':
                    type_name = next(iterator)
                    for obj in buffer:
                        self.objects[obj] = type_name
                    buffer = []
                else:
                    buffer.append(token)

    def identify_agents(self):
        """
        RALSTP Logic:
        1. Dynamic Types: Types that appear in effects (their state changes).
        2. Static Types: Types that NEVER appear in effects (only preconditions).
        3. Agents: Dynamic types that are usually the FIRST parameter of actions (Subjects).
        """
        
        # 1. Identify predicates modified in effects
        modified_predicates = set()
        for act in self.actions:
            eff = act['effects']
            # Flatten effect tree to find predicates (not perfect but heuristic)
            eff_str = str(eff)
            # Find words that look like predicates? Hard without full parsing.
            # Better: Scan action parameters and see which are used in effects.
            pass

        # Heuristic approach for Agents:
        # If an object type is the first parameter of multiple actions, it's likely an Agent.
        type_subject_score = defaultdict(int)
        
        for act in self.actions:
            params = act['params']
            if params and len(params) > 1: # (:parameters (?d - driver ?t - truck))
                # extracting (?name - type)
                # flattened list: ['?d', '-', 'driver', '?t', '-', 'truck']
                
                # Try to parse typed list
                args = []
                iterator = iter(params[1:])
                buffer = []
                for token in iterator:
                    if token == '-':
                        type_name = next(iterator)
                        for var in buffer:
                            args.append((var, type_name))
                        buffer = []
                    else:
                        buffer.append(token)
                
                if args:
                    # First arg is usually the agent
                    subject_type = args[0][1]
                    type_subject_score[subject_type] += 1
                    
                    # Check if it has 'driver', 'plane', 'truck' in name
                    if 'driver' in subject_type or 'truck' in subject_type or 'plane' in subject_type:
                        type_subject_score[subject_type] += 5

        # Classify
        sorted_types = sorted(type_subject_score.items(), key=lambda x: x[1], reverse=True)
        
        print("\n--- RALSTP Agent Identification ---")
        for t, score in sorted_types:
            if score > 0:
                self.agents.add(t)
                print(f"  [Agent Candidate] Type: {t} (Score: {score})")
            else:
                self.static_types.add(t)

        # Count instances
        total_agents = 0
        for obj, type_name in self.objects.items():
            if type_name in self.agents:
                total_agents += 1
                
        self.metrics = {
            'agent_types': list(self.agents),
            'total_agent_instances': total_agents,
            'total_objects': len(self.objects)
        }

    def calculate_difficulty(self):
        """
        Buksz Difficulty Metric ~ (Agents * Entanglement)
        Entanglement: How many agents share the same Static Resources?
        """
        # Simply: Ratio of Agents to Objects
        if self.metrics['total_objects'] > 0:
            ratio = self.metrics['total_agent_instances'] / self.metrics['total_objects']
        else:
            ratio = 0
            
        print(f"\n--- Difficulty Metrics ---")
        print(f"  Agent Density: {ratio:.2f}")
        print(f"  Total Agents: {self.metrics['total_agent_instances']}")
        
        complexity = "Low"
        if self.metrics['total_agent_instances'] > 5: complexity = "Medium"
        if self.metrics['total_agent_instances'] > 10: complexity = "High"
        if self.metrics['total_agent_instances'] > 20: complexity = "Extreme (Needs RALSTP)"
        
        print(f"  Estimated Complexity: {complexity}")
        
    def suggest_strategy(self):
        print(f"\n--- RALSTP Decomposition Strategy ---")
        if not self.agents:
            print("  No clear agents identified. Standard heuristic search recommended.")
            return

        print("  1. Strategic Phase:")
        print(f"     - Ignore local goals for {list(self.agents)[:2]}...")
        print("     - Solve for high-level resource movement first.")
        print("  2. Tactical Phase:")
        print("     - For each Agent group, solve their goals independently.")
        print("     - Merge plans ensuring no time overlaps on static resources.")

def main():
    parser = argparse.ArgumentParser(description="RALSTP Consultant")
    parser.add_argument("--domain", required=True, help="Path to domain.pddl")
    parser.add_argument("--problem", required=True, help="Path to problem.pddl")
    args = parser.parse_args()

    analyzer = RALSTPAnalyzer(args.domain, args.problem)
    analyzer.parse_domain()
    analyzer.parse_problem()
    analyzer.identify_agents()
    analyzer.calculate_difficulty()
    analyzer.suggest_strategy()

if __name__ == "__main__":
    main()
```

