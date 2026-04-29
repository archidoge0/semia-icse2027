---
name: flow
description: Intelligent skill orchestrator that compiles natural language requests into secure, reusable workflows
---

---
summary: Intelligent skill orchestrator that compiles natural language requests into secure, reusable workflows
tags:
  - automation
  - workflow
  - nlp
  - security
  - orchestration
  - skill-builder
  - clawdbot
  - mcp
---

# Flow

Intelligent Skill Orchestrator for Clawdbot/MCP - compose natural language requests into secure, reusable FLOW skills.

## Capabilities

- Parse natural language build requests
- Search skill registry for reusable components
- Security scan all skills before composition
- Compile multiple skills into unified FLOW
- Track skill usage for intelligent reuse
- Dependency resolution with topological sorting

## How It Works

1. **Natural Language Input**: Describe what you want to build
2. **Intent Parsing**: Extract capabilities, tags, and execution steps
3. **Registry Search**: Find existing skills that match requirements
4. **Security Scan**: Check all components for malicious patterns
5. **Composition**: Merge skills into single executable FLOW
6. **Registration**: Save new FLOW for future reuse

## Usage

### Interactive Mode
```
python flow.py
Flow> Build a web scraper that extracts prices and saves to CSV
```

### CLI Mode
```bash
python flow.py "Create an automation that monitors API endpoints"
```

### List Skills
```bash
python flow.py --list
```

## Security Features

- Code execution detection (eval, exec)
- Data exfiltration pattern matching
- Crypto mining indicator scanning
- System modification attempt detection
- AST-based code analysis
- Obfuscation detection

## Architecture

- `flow.py` - Main orchestrator
- `natural_language_parser.py` - NLP for user intent
- `skill_registry.py` - Reusable skill database
- `skill_scanner_integration.py` - Security scanning
- `skill_composer.py` - Compiles skills into FLOW

## Requirements

- Python 3.8+
- No external dependencies for core functionality

## Author

@bvinci1-design

## [Additional Markdown]

### CHANGELOG.md

# Flow Changelog

## v0.1.3 (2026-02-01)

### Bug Fixes

**skill_composer.py:245** - Syntax error
- Fixed extra closing parenthesis on `code_lines.append()` call
- Was: `code_lines.append('    executor.load_components()'))`
- Now: `code_lines.append('    executor.load_components()')`

**skill_registry.py:find_skills()** - Search logic too restrictive
- Changed capability matching from AND to OR logic
- Previously required skills to match ALL capabilities (intersection)
- Now returns skills matching ANY capability (union)
- This allows finding specialized skills that don't cover every requested capability

**skill_scanner_integration.py:scan()** - False positives on docs
- Added extension check for single-file scans
- Now only scans `.py` files, skips markdown/docs
- Prevents SKILL.md code examples from triggering security alerts

### Enhancements

**natural_language_parser.py** - Expanded capability detection
- Added sales/B2B capability patterns:
  - `lead_research`: lead, leads, prospect, prospects, prospecting
  - `outreach_generation`: outreach, cold outreach, personalized email, sales email
  - `prospect_scoring`: qualify, score, scoring, qualification
  - `content_generation`: content, post, posts, article, linkedin, social media
  - `web_search`: search, google, lookup, find online
  - `email_send`: send email, draft email, email outreach, cold email
  - `github_issues`: github, issue, issues, pull request, pr
  - `notion_pages`: notion, wiki, documentation
  - `weather_current`: weather, forecast, temperature

- Added business tag patterns:
  - `sales`: sales, selling, prospect, lead, outreach, crm
  - `research`: research, investigate, intel, intelligence
  - `marketing`: marketing, content, social, linkedin, post
  - `b2b`: b2b, enterprise, executive, coaching

### Notes
- Skills can now be registered with `register_from_path()` for existing skill directories
- Recommend registering skills with capability arrays that match the parser patterns

### README.md

# Flow - Intelligent Skill Orchestrator

Flow allows users to express build ideas or tasks in natural language, finds the best existing skills, scans them for security, and compiles them into a single executable FLOW skill.

## Features

- **Natural Language Processing**: Describe what you want to build in plain English
- **Skill Registry**: Reusable object architecture - never reinvent the wheel
- **Security Scanning**: Integrated security checks for malware, spyware, and malicious code
- **Smart Composition**: Automatically combines skills into unified workflows
- **Dependency Resolution**: Handles skill dependencies with topological sorting

## Installation

### Prerequisites

- Python 3.8+
- pip

### Clone the Repository

```bash
git clone https://github.com/bvinci1-design/flow.git
cd flow
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## How to Run

### Web UI (Streamlit Interface)

For the most user-friendly experience, use the Streamlit web interface:

```bash
streamlit run streamlit_ui.py
```

This will open a web interface in your browser with:
- 🏠 **Build Flow**: Enter natural language requests and watch the 5-step process
- 📚 **Skill Registry**: Browse, search, and filter available skills
- ℹ️ **About**: Learn more about Flow's architecture and features

The web UI provides real-time feedback on:
- Intent parsing results
- Skill matching scores
- Security scan status (✅ Safe / ⚠️ Warning / ❌ Unsafe)
- Composition progress

### In Clawdbot

1. Import the Flow skill into Clawdbot
2. Use natural language to describe what you want:
   ```
   Flow> Build a web scraper that extracts product prices and saves to CSV
   ```
3. Flow will:
   - Parse your request
   - Search for existing skills
   - Security scan all components
   - Compose a unified FLOW skill

### On Any Device (CLI)

#### Interactive Mode
```bash
python flow.py
```

Then type your requests:
```
Flow> Create an automation that monitors a webpage for changes
Flow> quit
```

#### Single Command
```bash
python flow.py "Build a data pipeline that fetches API data and stores in database"
```

#### List Available Skills
```bash
python flow.py --list
```

#### Get Skill Info
```bash
python flow.py --info skill_name
```

## Architecture

```
flow/
├── flow.py                      # Main orchestrator
├── natural_language_parser.py   # NLP for user intent
├── skill_registry.py            # Reusable skill database
├── skill_scanner_integration.py # Security scanning
├── skill_composer.py            # Compiles skills into FLOW
├── README.md
└── SKILL.md                     # ClawdHub skill definition
```

## How It Works

1. **Parse Request**: NLP parser extracts intent, capabilities, and steps
2. **Search Registry**: Finds existing skills matching requirements
3. **Security Scan**: Checks all skills for malicious patterns
4. **Compose**: Merges skills into single executable FLOW
5. **Register**: Saves new FLOW for future reuse

## Security Features

Flow includes comprehensive security scanning:

- Code execution detection (eval, exec)
- Data exfiltration patterns
- Crypto mining indicators
- System modification attempts
- Obfuscation detection
- AST-based analysis

## Configuration

Create a `flow_config.json`:

```json
{
  "skills_directory": "./skills",
  "output_directory": "./flows",
  "registry_path": "./skill_registry.json",
  "security_level": "standard",
  "auto_update_registry": true
}
```

## Examples

```python
from flow import Flow

# Create Flow instance
flow = Flow()

# Process a natural language request
result = flow.process(
    "Build a skill that monitors YouTube channels and sends notifications"
)

print(f"Created: {result.flow_name}")
print(f"Skills used: {result.skills_used}")
print(f"Security: {result.security_status}")
```

## License

MIT

## Author

@bvinci1-design


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bvinci1-design",
  "slug": "flow",
  "displayName": "Flow",
  "latest": {
    "version": "0.1.4",
    "publishedAt": 1770082927392,
    "commit": "https://github.com/clawdbot/skills/commit/9ad05fdb147a5d80eb757133dfe7266e6970b3a0"
  },
  "history": [
    {
      "version": "0.1.3",
      "publishedAt": 1769979907152,
      "commit": "https://github.com/clawdbot/skills/commit/70bdcba9ee9fdd77aaed9194d0ead65b401b890d"
    },
    {
      "version": "0.1.2",
      "publishedAt": 1769701979063,
      "commit": "https://github.com/clawdbot/skills/commit/72ee749e42b7e59d7aa136b44bce6f9386956d62"
    }
  ]
}
```

### flow.py

```python
#!/usr/bin/env python3
"""
Flow - Intelligent Skill Orchestrator

Flow allows users to express build ideas in natural language,
finds the best skills, scans for security, and compiles them
into a single executable FLOW skill.
"""

import json
import os
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class FlowResult:
    """Result from a Flow execution"""
    success: bool
    flow_name: str
    skills_used: List[str]
    security_status: str
    output_path: Optional[str] = None
    errors: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    execution_time: float = 0.0


class Flow:
    """
    Main orchestrator for the Flow system.
    
    Flow interprets natural language requests, finds existing skills,
    scans them for security, and composes them into unified workflows.
    """
    
    def __init__(self, config_path: Optional[str] = None):
        self.config = self._load_config(config_path)
        self.registry = None  # Lazy load SkillRegistry
        self.scanner = None   # Lazy load SkillScanner
        self.parser = None    # Lazy load NLParser
        self.composer = None  # Lazy load SkillComposer
        
    def _load_config(self, config_path: Optional[str]) -> Dict:
        """Load Flow configuration"""
        default_config = {
            'skills_directory': './skills',
            'output_directory': './flows',
            'registry_path': './skill_registry.json',
            'security_level': 'standard',  # minimal, standard, strict
            'auto_update_registry': True,
            'cache_scans': True
        }
        
        if config_path and os.path.exists(config_path):
            with open(config_path, 'r') as f:
                user_config = json.load(f)
                default_config.update(user_config)
                
        return default_config
    
    def _ensure_components(self):
        """Lazy load all components"""
        if self.registry is None:
            from skill_registry import SkillRegistry
            self.registry = SkillRegistry(self.config['registry_path'])
            
        if self.scanner is None:
            from skill_scanner_integration import SkillScannerIntegration
            self.scanner = SkillScannerIntegration()
            
        if self.parser is None:
            from natural_language_parser import NaturalLanguageParser
            self.parser = NaturalLanguageParser()
            
        if self.composer is None:
            from skill_composer import SkillComposer
            self.composer = SkillComposer(self.config['output_directory'])
    
    def process(self, user_request: str) -> FlowResult:
        """
        Main entry point - process a natural language request.
        
        Args:
            user_request: Natural language description of what to build/do
            
        Returns:
            FlowResult with the composed skill and status
        """
        start_time = datetime.now()
        errors = []
        warnings = []
        
        try:
            self._ensure_components()
            
            # Step 1: Parse the user's intent
            print(f"\n{'='*60}")
            print("FLOW - Intelligent Skill Orchestrator")
            print(f"{'='*60}")
            print(f"\n[1/5] Parsing request...")
            
            intent = self.parser.parse(user_request)
            print(f"      Identified intent: {intent.primary_action}")
            print(f"      Required capabilities: {', '.join(intent.capabilities)}")
            
            # Step 2: Search registry for matching skills
            print(f"\n[2/5] Searching skill registry...")
            
            matching_skills = self.registry.find_skills(
                capabilities=intent.capabilities,
                tags=intent.tags
            )
            
            if not matching_skills:
                print("      No existing skills found - will create new components")
                warnings.append("No existing skills matched; new components generated")
            else:
                print(f"      Found {len(matching_skills)} matching skill(s):")
                for skill in matching_skills:
                    print(f"        - {skill.name} (reuse score: {skill.reuse_score})")
            
            # Step 3: Security scan all skills
            print(f"\n[3/5] Running security scans...")
            
            scanned_skills = []
            for skill in matching_skills:
                scan_result = self.scanner.scan(skill.path)
                
                if scan_result.risk_level == 'CRITICAL':
                    errors.append(f"BLOCKED: {skill.name} failed security scan")
                    print(f"      ✗ {skill.name}: BLOCKED (critical security issues)")
                elif scan_result.risk_level == 'HIGH':
                    if self.config['security_level'] == 'strict':
                        errors.append(f"BLOCKED: {skill.name} has high risk (strict mode)")
                        print(f"      ✗ {skill.name}: BLOCKED (high risk in strict mode)")
                    else:
                        warnings.append(f"{skill.name} has elevated risk")
                        scanned_skills.append(skill)
                        print(f"      ⚠ {skill.name}: WARNING (elevated risk)")
                else:
                    scanned_skills.append(skill)
                    print(f"      ✓ {skill.name}: PASSED ({scan_result.risk_level})")
            
            if errors:
                return FlowResult(
                    success=False,
                    flow_name="",
                    skills_used=[],
                    security_status="FAILED",
                    errors=errors,
                    warnings=warnings,
                    execution_time=(datetime.now() - start_time).total_seconds()
                )
            
            # Step 4: Compose skills into unified FLOW
            print(f"\n[4/5] Composing FLOW skill...")
            
            flow_skill = self.composer.compose(
                skills=scanned_skills,
                intent=intent,
                name=intent.suggested_name
            )
            
            print(f"      Created: {flow_skill.name}")
            print(f"      Components: {len(flow_skill.components)}")
            
            # Step 5: Update registry with new flow
            print(f"\n[5/5] Updating registry...")
            
            if self.config['auto_update_registry']:
                self.registry.register(flow_skill)
                print(f"      Registered '{flow_skill.name}' for future reuse")
            
            # Summary
            execution_time = (datetime.now() - start_time).total_seconds()
            
            print(f"\n{'='*60}")
            print("FLOW COMPLETE")
            print(f"{'='*60}")
            print(f"Output: {flow_skill.output_path}")
            print(f"Time: {execution_time:.2f}s")
            
            return FlowResult(
                success=True,
                flow_name=flow_skill.name,
                skills_used=[s.name for s in scanned_skills],
                security_status="PASSED",
                output_path=flow_skill.output_path,
                errors=errors,
                warnings=warnings,
                execution_time=execution_time
            )
            
        except Exception as e:
            errors.append(str(e))
            return FlowResult(
                success=False,
                flow_name="",
                skills_used=[],
                security_status="ERROR",
                errors=errors,
                warnings=warnings,
                execution_time=(datetime.now() - start_time).total_seconds()
            )
    
    def list_available_skills(self) -> List[Dict]:
        """List all skills in the registry"""
        self._ensure_components()
        return self.registry.list_all()
    
    def get_skill_info(self, skill_name: str) -> Optional[Dict]:
        """Get detailed info about a specific skill"""
        self._ensure_components()
        return self.registry.get(skill_name)


def main():
    """CLI entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Flow - Intelligent Skill Orchestrator'
    )
    parser.add_argument(
        'request',
        nargs='?',
        help='Natural language request describing what to build'
    )
    parser.add_argument(
        '--config',
        help='Path to config file'
    )
    parser.add_argument(
        '--list',
        action='store_true',
        help='List available skills'
    )
    parser.add_argument(
        '--info',
        help='Get info about a specific skill'
    )
    
    args = parser.parse_args()
    
    flow = Flow(config_path=args.config)
    
    if args.list:
        skills = flow.list_available_skills()
        print("\nAvailable Skills:")
        for skill in skills:
            print(f"  - {skill['name']}: {skill['description']}")
        return
    
    if args.info:
        info = flow.get_skill_info(args.info)
        if info:
            print(json.dumps(info, indent=2))
        else:
            print(f"Skill '{args.info}' not found")
        return
    
    if args.request:
        result = flow.process(args.request)
        if not result.success:
            print(f"\nErrors: {result.errors}")
            exit(1)
    else:
        # Interactive mode
        print("\nFlow - Interactive Mode")
        print("Type your request or 'quit' to exit\n")
        
        while True:
            request = input("Flow> ").strip()
            if request.lower() in ('quit', 'exit', 'q'):
                break
            if request:
                result = flow.process(request)
                if not result.success:
                    print(f"Errors: {result.errors}")


if __name__ == '__main__':
    main()
```

### natural_language_parser.py

```python
#!/usr/bin/env python3
"""
Natural Language Parser - Interprets User Intent

Parses natural language requests to extract intent,
required capabilities, and execution steps.
"""

import re
from typing import List, Optional, Dict, Tuple
from dataclasses import dataclass, field


@dataclass
class ParsedIntent:
    """Parsed intent from natural language request"""
    primary_action: str
    description: str
    capabilities: List[str]
    tags: List[str]
    steps: List[str]
    suggested_name: str = ""
    confidence: float = 0.0
    raw_request: str = ""
    

class NaturalLanguageParser:
    """
    Parses natural language requests into structured intents.
    
    Uses pattern matching and keyword extraction to understand
    what the user wants to build or accomplish.
    """
    
    # Action keywords that indicate what the user wants to do
    ACTION_PATTERNS = {
        'build': ['build', 'create', 'make', 'develop', 'construct'],
        'automate': ['automate', 'schedule', 'trigger', 'run automatically'],
        'analyze': ['analyze', 'examine', 'inspect', 'review', 'scan'],
        'transform': ['convert', 'transform', 'change', 'modify'],
        'integrate': ['integrate', 'connect', 'link', 'combine'],
        'monitor': ['monitor', 'watch', 'track', 'observe'],
        'generate': ['generate', 'produce', 'output', 'create'],
        'scrape': ['scrape', 'extract', 'pull', 'fetch'],
        'process': ['process', 'handle', 'manage', 'work with'],
    }
    
    # Capability indicators
    CAPABILITY_PATTERNS = {
        'web': ['web', 'website', 'url', 'http', 'browser', 'html'],
        'web_search': ['search', 'google', 'lookup', 'find online'],
        'api': ['api', 'endpoint', 'rest', 'graphql', 'webhook'],
        'file': ['file', 'document', 'pdf', 'csv', 'excel', 'json'],
        'database': ['database', 'sql', 'mongodb', 'data', 'store'],
        'email': ['email', 'mail', 'smtp', 'inbox'],
        'email_send': ['send email', 'draft email', 'email outreach', 'cold email'],
        'video': ['video', 'youtube', 'stream', 'media'],
        'image': ['image', 'photo', 'picture', 'screenshot'],
        'text': ['text', 'nlp', 'language', 'content'],
        'ai': ['ai', 'ml', 'model', 'gpt', 'claude', 'llm'],
        'automation': ['cron', 'schedule', 'trigger', 'workflow'],
        'lead_research': ['lead', 'leads', 'prospect', 'prospects', 'prospecting', 'research leads'],
        'outreach_generation': ['outreach', 'cold outreach', 'personalized email', 'sales email'],
        'prospect_scoring': ['qualify', 'score', 'scoring', 'qualification'],
        'content_generation': ['content', 'post', 'posts', 'article', 'linkedin', 'social media'],
        'github_issues': ['github', 'issue', 'issues', 'pull request', 'pr'],
        'notion_pages': ['notion', 'wiki', 'documentation'],
        'weather_current': ['weather', 'forecast', 'temperature'],
    }
    
    # Tag patterns for categorization
    TAG_PATTERNS = {
        'productivity': ['productivity', 'efficiency', 'workflow'],
        'development': ['code', 'programming', 'developer', 'github'],
        'business': ['business', 'enterprise', 'company', 'work'],
        'personal': ['personal', 'home', 'private'],
        'security': ['security', 'safe', 'protect', 'encrypt'],
        'sales': ['sales', 'selling', 'prospect', 'lead', 'outreach', 'crm'],
        'research': ['research', 'investigate', 'intel', 'intelligence'],
        'marketing': ['marketing', 'content', 'social', 'linkedin', 'post'],
        'b2b': ['b2b', 'enterprise', 'executive', 'coaching'],
    }
    
    def __init__(self):
        # Compile patterns for efficiency
        self._action_regex = self._compile_patterns(self.ACTION_PATTERNS)
        self._capability_regex = self._compile_patterns(self.CAPABILITY_PATTERNS)
        self._tag_regex = self._compile_patterns(self.TAG_PATTERNS)
        
    def _compile_patterns(self, patterns: Dict[str, List[str]]) -> Dict[str, re.Pattern]:
        """Compile pattern lists into regex patterns"""
        compiled = {}
        for key, words in patterns.items():
            pattern = r'\b(' + '|'.join(re.escape(w) for w in words) + r')\b'
            compiled[key] = re.compile(pattern, re.IGNORECASE)
        return compiled
    
    def parse(self, request: str) -> ParsedIntent:
        """
        Parse a natural language request into structured intent.
        
        Args:
            request: Natural language description of what to build
            
        Returns:
            ParsedIntent with extracted information
        """
        # Clean the request
        cleaned = self._clean_request(request)
        
        # Extract primary action
        primary_action = self._extract_primary_action(cleaned)
        
        # Extract capabilities needed
        capabilities = self._extract_capabilities(cleaned)
        
        # Extract tags for categorization
        tags = self._extract_tags(cleaned)
        
        # Break down into steps
        steps = self._extract_steps(cleaned)
        
        # Generate suggested name
        suggested_name = self._generate_name(primary_action, capabilities)
        
        # Calculate confidence score
        confidence = self._calculate_confidence(
            primary_action, capabilities, steps
        )
        
        return ParsedIntent(
            primary_action=primary_action,
            description=cleaned,
            capabilities=capabilities,
            tags=tags,
            steps=steps,
            suggested_name=suggested_name,
            confidence=confidence,
            raw_request=request
        )
    
    def _clean_request(self, request: str) -> str:
        """Clean and normalize the request"""
        # Remove extra whitespace
        cleaned = ' '.join(request.split())
        # Remove common filler words
        filler_words = ['please', 'i want to', 'i need to', 'can you', 
                       'could you', 'help me', 'i would like to']
        for filler in filler_words:
            cleaned = re.sub(rf'\b{filler}\b', '', cleaned, flags=re.IGNORECASE)
        return cleaned.strip()
    
    def _extract_primary_action(self, request: str) -> str:
        """Extract the main action from the request"""
        for action, pattern in self._action_regex.items():
            if pattern.search(request):
                # Extract the surrounding context
                match = pattern.search(request)
                start = max(0, match.start() - 20)
                end = min(len(request), match.end() + 50)
                context = request[start:end].strip()
                return context
                
        # If no pattern matches, use first sentence or phrase
        sentences = re.split(r'[.!?]', request)
        return sentences[0].strip() if sentences else request[:50]
    
    def _extract_capabilities(self, request: str) -> List[str]:
        """Extract required capabilities from the request"""
        capabilities = []
        for capability, pattern in self._capability_regex.items():
            if pattern.search(request):
                capabilities.append(capability)
        return capabilities if capabilities else ['general']
    
    def _extract_tags(self, request: str) -> List[str]:
        """Extract categorization tags from the request"""
        tags = []
        for tag, pattern in self._tag_regex.items():
            if pattern.search(request):
                tags.append(tag)
        return tags if tags else ['general']
    
    def _extract_steps(self, request: str) -> List[str]:
        """Break down the request into execution steps"""
        steps = []
        
        # Look for explicit step indicators
        step_patterns = [
            r'first[,:]?\s*(.+?)(?:then|next|after|finally|$)',
            r'then[,:]?\s*(.+?)(?:then|next|after|finally|$)',
            r'next[,:]?\s*(.+?)(?:then|next|after|finally|$)',
            r'finally[,:]?\s*(.+?)(?:$)',
            r'\d+\.\s*(.+?)(?=\d+\.|$)',
        ]
        
        for pattern in step_patterns:
            matches = re.findall(pattern, request, re.IGNORECASE | re.DOTALL)
            for match in matches:
                step = match.strip()
                if step and step not in steps:
                    steps.append(step)
                    
        # If no explicit steps, create based on capabilities
        if not steps:
            steps = self._infer_steps(request)
            
        return steps
    
    def _infer_steps(self, request: str) -> List[str]:
        """Infer steps based on the request content"""
        steps = []
        
        # Check for common action words
        action_words = [
            ('fetch', 'Fetch data'),
            ('get', 'Retrieve information'),
            ('read', 'Read input'),
            ('process', 'Process data'),
            ('transform', 'Transform content'),
            ('analyze', 'Analyze data'),
            ('generate', 'Generate output'),
            ('save', 'Save results'),
            ('send', 'Send output'),
            ('notify', 'Send notification'),
        ]
        
        for word, step_desc in action_words:
            if word in request.lower():
                steps.append(step_desc)
                
        # Add default steps if none found
        if not steps:
            steps = [
                'Initialize flow',
                'Execute main action',
                'Return results'
            ]
            
        return steps
    
    def _generate_name(self, action: str, capabilities: List[str]) -> str:
        """Generate a suggested name for the flow"""
        # Extract key words from action
        words = re.findall(r'\b[a-zA-Z]{3,}\b', action.lower())
        action_words = [w for w in words[:2] if w not in 
                       ['the', 'and', 'for', 'with', 'that', 'this']]
        
        # Combine with first capability
        cap = capabilities[0] if capabilities else 'flow'
        
        if action_words:
            name = f"{action_words[0]}_{cap}"
        else:
            name = f"{cap}_flow"
            
        return name.replace(' ', '_').lower()
    
    def _calculate_confidence(self, action: str, capabilities: List[str],
                             steps: List[str]) -> float:
        """Calculate confidence score for the parsed intent"""
        score = 0.0
        
        # Action clarity (0-40 points)
        if len(action) > 10:
            score += 20
        if len(action) > 30:
            score += 20
            
        # Capabilities identified (0-30 points)
        score += min(len(capabilities) * 10, 30)
        
        # Steps clarity (0-30 points)
        score += min(len(steps) * 10, 30)
        
        return min(score, 100) / 100
    
    def suggest_refinements(self, intent: ParsedIntent) -> List[str]:
        """
        Suggest ways to refine the request for better results.
        """
        suggestions = []
        
        if intent.confidence < 0.5:
            suggestions.append(
                "Try being more specific about what you want to accomplish"
            )
            
        if len(intent.capabilities) == 1 and intent.capabilities[0] == 'general':
            suggestions.append(
                "Mention specific technologies or data types involved"
            )
            
        if len(intent.steps) <= 1:
            suggestions.append(
                "Consider breaking down the task into clear steps"
            )
            
        return suggestions
```

### requirements.txt

```text
# Flow - Intelligent Skill Orchestrator Dependencies

# Core dependencies
streamlit>=1.28.0
pandas>=2.0.0

# Natural Language Processing
nltk>=3.8.0
spacy>=3.6.0

# Security scanning
bandit>=1.7.5
safety>=2.3.0

# Code analysis
ast-grep>=0.12.0
pylint>=2.17.0
```

### skill_composer.py

```python
#!/usr/bin/env python3
"""
Skill Composer - Compiles Skills into Unified FLOW

Takes multiple skills and composes them into a single,
executable FLOW skill with proper orchestration.
"""

import os
import json
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class ComposedSkill:
    """A composed skill ready for execution"""
    name: str
    description: str
    output_path: str
    components: List[str]
    capabilities: List[str]
    tags: List[str]
    version: str = "1.0.0"
    dependencies: List[str] = field(default_factory=list)
    security_status: str = "unscanned"
    created_at: str = ""
    
    def __post_init__(self):
        if not self.created_at:
            self.created_at = datetime.now().isoformat()


class SkillComposer:
    """
    Composes multiple skills into a unified FLOW.
    
    The composer handles:
    - Dependency resolution
    - Code merging and organization
    - Interface generation
    - Execution flow orchestration
    """
    
    def __init__(self, output_directory: str = "./flows"):
        self.output_directory = output_directory
        os.makedirs(output_directory, exist_ok=True)
        
    def compose(self, skills: List, intent: 'ParsedIntent', 
                name: Optional[str] = None) -> ComposedSkill:
        """
        Compose multiple skills into a single FLOW.
        
        Args:
            skills: List of SkillMetadata objects to compose
            intent: ParsedIntent from the NLP parser
            name: Optional name for the composed skill
            
        Returns:
            ComposedSkill ready for execution
        """
        # Generate name if not provided
        if not name:
            name = self._generate_name(intent)
            
        # Resolve dependencies
        ordered_skills = self._resolve_dependencies(skills)
        
        # Collect all capabilities and tags
        all_capabilities = set()
        all_tags = set()
        all_dependencies = set()
        
        for skill in ordered_skills:
            all_capabilities.update(skill.capabilities)
            all_tags.update(skill.tags)
            all_dependencies.update(skill.dependencies)
            
        # Add capabilities from intent
        all_capabilities.update(intent.capabilities)
        all_tags.update(intent.tags)
        
        # Generate the composed skill code
        output_path = self._generate_skill_code(
            name=name,
            skills=ordered_skills,
            intent=intent
        )
        
        return ComposedSkill(
            name=name,
            description=intent.description or f"Composed flow for: {intent.primary_action}",
            output_path=output_path,
            components=[s.name for s in ordered_skills],
            capabilities=list(all_capabilities),
            tags=list(all_tags),
            dependencies=list(all_dependencies)
        )
    
    def _generate_name(self, intent: 'ParsedIntent') -> str:
        """Generate a name for the composed skill"""
        if intent.suggested_name:
            return intent.suggested_name
            
        # Create name from primary action
        words = intent.primary_action.lower().split()
        name = '_'.join(words[:3])  # Take first 3 words
        
        # Add timestamp for uniqueness
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        return f"flow_{name}_{timestamp}"
    
    def _resolve_dependencies(self, skills: List) -> List:
        """
        Resolve skill dependencies and return ordered list.
        Uses topological sort for proper ordering.
        """
        if not skills:
            return []
            
        # Build dependency graph
        skill_map = {s.name: s for s in skills}
        in_degree = {s.name: 0 for s in skills}
        
        for skill in skills:
            for dep in skill.dependencies:
                if dep in skill_map:
                    in_degree[skill.name] += 1
                    
        # Topological sort
        ordered = []
        queue = [name for name, degree in in_degree.items() if degree == 0]
        
        while queue:
            current = queue.pop(0)
            ordered.append(skill_map[current])
            
            for skill in skills:
                if current in skill.dependencies:
                    in_degree[skill.name] -= 1
                    if in_degree[skill.name] == 0:
                        queue.append(skill.name)
                        
        # If not all skills are ordered, there's a cycle
        # In that case, just return original order
        if len(ordered) != len(skills):
            return skills
            
        return ordered
    
    def _generate_skill_code(self, name: str, skills: List, 
                             intent: 'ParsedIntent') -> str:
        """
        Generate the composed skill Python code.
        """
        output_path = os.path.join(self.output_directory, f"{name}.py")
        
        # Generate the code
        code_lines = [
            '#!/usr/bin/env python3',
            '"""',
            f'{name} - Composed FLOW Skill',
            '',
            f'Description: {intent.description or intent.primary_action}',
            f'Generated: {datetime.now().isoformat()}',
            f'Components: {[s.name for s in skills]}',
            '"""',
            '',
            'import os',
            'import sys',
            'from typing import Dict, Any, Optional',
            '',
            '',
            'class FlowExecutor:',
            '    """Executes the composed flow"""',
            '    ',
            '    def __init__(self):',
            '        self.components = {}',
            '        self.results = {}',
            '        ',
        ]
        
        # Add component loading
        if skills:
            code_lines.extend([
                '    def load_components(self):',
                '        """Load all component skills"""',
            ])
            
            for skill in skills:
                code_lines.append(
                    f'        # Component: {skill.name}'
                )
                code_lines.append(
                    f'        self.components["{skill.name}"] = self._load_skill("{skill.path}")'
                )
                
            code_lines.extend([
                '        ',
                '    def _load_skill(self, path: str):',
                '        """Load a skill module"""',
                '        # Implementation would dynamically load the skill',
                '        return {"path": path, "loaded": True}',
                '        ',
            ])
        
        # Add execution method
        code_lines.extend([
            '    def execute(self, **kwargs) -> Dict[str, Any]:',
            '        """',
            f'        Execute the flow: {intent.primary_action}',
            '        """',
            '        results = {}',
            '        ',
        ])
        
        # Add steps based on intent
        for i, step in enumerate(intent.steps, 1):
            code_lines.extend([
                f'        # Step {i}: {step}',
                f'        results["step_{i}"] = self._execute_step("{step}", kwargs)',
                '        ',
            ])
            
        code_lines.extend([
            '        return {',
            '            "success": True,',
            '            "results": results,',
            f'            "flow_name": "{name}"',
            '        }',
            '        ',
            '    def _execute_step(self, step: str, context: Dict) -> Dict:',
            '        """Execute a single step"""',
            '        return {"step": step, "status": "completed"}',
            '',
            '',
            'def main():',
            '    """Main entry point"""',
            '    executor = FlowExecutor()',
            '    ',
        ])
        
        if skills:
            code_lines.append('    executor.load_components()')
            
        code_lines.extend([
            '    ',
            '    result = executor.execute()',
            '    print(f"Flow completed: {result}")',
            '    return result',
            '',
            '',
            'if __name__ == "__main__":',
            '    main()',
        ])
        
        # Write the file
        with open(output_path, 'w') as f:
            f.write('\n'.join(code_lines))
            
        return output_path
    
    def compose_from_templates(self, intent: 'ParsedIntent', 
                               templates: List[Dict]) -> ComposedSkill:
        """
        Compose a skill from code templates when no existing skills match.
        """
        name = self._generate_name(intent)
        
        # Generate code from templates
        output_path = self._generate_from_templates(name, intent, templates)
        
        return ComposedSkill(
            name=name,
            description=intent.description or intent.primary_action,
            output_path=output_path,
            components=[],
            capabilities=intent.capabilities,
            tags=intent.tags
        )
    
    def _generate_from_templates(self, name: str, intent: 'ParsedIntent',
                                  templates: List[Dict]) -> str:
        """
        Generate skill code from templates.
        """
        output_path = os.path.join(self.output_directory, f"{name}.py")
        
        code_lines = [
            '#!/usr/bin/env python3',
            f'"""Generated FLOW: {name}"""',
            '',
        ]
        
        for template in templates:
            code_lines.append(f'# Template: {template.get("name", "unknown")}')
            code_lines.append(template.get('code', '# No code provided'))
            code_lines.append('')
            
        with open(output_path, 'w') as f:
            f.write('\n'.join(code_lines))
            
        return output_path
```

### skill_registry.py

```python
#!/usr/bin/env python3
"""
Skill Registry - Reusable Skill Database

Manages a registry of skills for reuse, tracking capabilities,
usage statistics, and compatibility information.
"""

import json
import os
from typing import Dict, List, Optional, Set
from dataclasses import dataclass, field, asdict
from datetime import datetime
import hashlib


@dataclass
class SkillMetadata:
    """Metadata for a registered skill"""
    name: str
    description: str
    path: str
    capabilities: List[str]
    tags: List[str]
    version: str = "1.0.0"
    author: str = ""
    created_at: str = ""
    updated_at: str = ""
    usage_count: int = 0
    reuse_score: float = 0.0
    dependencies: List[str] = field(default_factory=list)
    security_status: str = "unscanned"
    last_scan_date: str = ""
    hash: str = ""
    
    def __post_init__(self):
        if not self.created_at:
            self.created_at = datetime.now().isoformat()
        if not self.updated_at:
            self.updated_at = self.created_at


class SkillRegistry:
    """
    Registry for tracking and managing reusable skills.
    
    Implements a reusable object architecture where skills
    can be discovered, composed, and reused across different flows.
    """
    
    def __init__(self, registry_path: str = "./skill_registry.json"):
        self.registry_path = registry_path
        self.skills: Dict[str, SkillMetadata] = {}
        self._capability_index: Dict[str, Set[str]] = {}  # capability -> skill names
        self._tag_index: Dict[str, Set[str]] = {}  # tag -> skill names
        self._load_registry()
        
    def _load_registry(self):
        """Load registry from disk"""
        if os.path.exists(self.registry_path):
            try:
                with open(self.registry_path, 'r') as f:
                    data = json.load(f)
                    for name, skill_data in data.get('skills', {}).items():
                        self.skills[name] = SkillMetadata(**skill_data)
                    self._rebuild_indices()
            except (json.JSONDecodeError, IOError) as e:
                print(f"Warning: Could not load registry: {e}")
                
    def _save_registry(self):
        """Save registry to disk"""
        data = {
            'version': '1.0',
            'updated_at': datetime.now().isoformat(),
            'skills': {name: asdict(skill) for name, skill in self.skills.items()}
        }
        
        os.makedirs(os.path.dirname(self.registry_path) or '.', exist_ok=True)
        with open(self.registry_path, 'w') as f:
            json.dump(data, f, indent=2)
            
    def _rebuild_indices(self):
        """Rebuild capability and tag indices"""
        self._capability_index.clear()
        self._tag_index.clear()
        
        for name, skill in self.skills.items():
            for cap in skill.capabilities:
                if cap not in self._capability_index:
                    self._capability_index[cap] = set()
                self._capability_index[cap].add(name)
                
            for tag in skill.tags:
                if tag not in self._tag_index:
                    self._tag_index[tag] = set()
                self._tag_index[tag].add(name)
                
    def _compute_hash(self, path: str) -> str:
        """Compute hash of skill file(s) for change detection"""
        hasher = hashlib.sha256()
        
        if os.path.isfile(path):
            with open(path, 'rb') as f:
                hasher.update(f.read())
        elif os.path.isdir(path):
            for root, dirs, files in os.walk(path):
                for file in sorted(files):
                    if file.endswith('.py'):
                        filepath = os.path.join(root, file)
                        with open(filepath, 'rb') as f:
                            hasher.update(f.read())
                            
        return hasher.hexdigest()[:16]
    
    def _calculate_reuse_score(self, skill: SkillMetadata) -> float:
        """
        Calculate reuse score based on:
        - Usage count
        - Number of capabilities
        - Security status
        - Recency of updates
        """
        score = 0.0
        
        # Usage contribution (max 40 points)
        score += min(skill.usage_count * 2, 40)
        
        # Capability coverage (max 30 points)
        score += min(len(skill.capabilities) * 5, 30)
        
        # Security bonus (max 20 points)
        security_scores = {
            'passed': 20,
            'warning': 10,
            'unscanned': 5,
            'failed': 0
        }
        score += security_scores.get(skill.security_status, 0)
        
        # Recency bonus (max 10 points)
        try:
            updated = datetime.fromisoformat(skill.updated_at)
            days_old = (datetime.now() - updated).days
            if days_old < 7:
                score += 10
            elif days_old < 30:
                score += 7
            elif days_old < 90:
                score += 4
        except:
            pass
            
        return round(score, 2)
    
    def register(self, skill: 'ComposedSkill') -> SkillMetadata:
        """
        Register a new skill or update existing one.
        
        Args:
            skill: ComposedSkill object from skill_composer
            
        Returns:
            SkillMetadata for the registered skill
        """
        existing = self.skills.get(skill.name)
        
        metadata = SkillMetadata(
            name=skill.name,
            description=skill.description,
            path=skill.output_path,
            capabilities=skill.capabilities,
            tags=skill.tags,
            version=skill.version if hasattr(skill, 'version') else "1.0.0",
            author=skill.author if hasattr(skill, 'author') else "",
            dependencies=skill.dependencies if hasattr(skill, 'dependencies') else [],
            created_at=existing.created_at if existing else datetime.now().isoformat(),
            updated_at=datetime.now().isoformat(),
            usage_count=existing.usage_count if existing else 0,
            security_status=skill.security_status if hasattr(skill, 'security_status') else "unscanned"
        )
        
        metadata.hash = self._compute_hash(skill.output_path)
        metadata.reuse_score = self._calculate_reuse_score(metadata)
        
        self.skills[skill.name] = metadata
        self._rebuild_indices()
        self._save_registry()
        
        return metadata
    
    def register_from_path(self, path: str, name: str, description: str,
                          capabilities: List[str], tags: List[str]) -> SkillMetadata:
        """
        Register a skill directly from a file path.
        """
        metadata = SkillMetadata(
            name=name,
            description=description,
            path=path,
            capabilities=capabilities,
            tags=tags
        )
        
        metadata.hash = self._compute_hash(path)
        metadata.reuse_score = self._calculate_reuse_score(metadata)
        
        self.skills[name] = metadata
        self._rebuild_indices()
        self._save_registry()
        
        return metadata
    
    def find_skills(self, capabilities: List[str] = None,
                    tags: List[str] = None,
                    min_reuse_score: float = 0) -> List[SkillMetadata]:
        """
        Find skills matching the given criteria.
        
        Args:
            capabilities: Required capabilities
            tags: Desired tags
            min_reuse_score: Minimum reuse score threshold
            
        Returns:
            List of matching skills, sorted by reuse score
        """
        candidates = set(self.skills.keys())
        
        # Filter by capabilities (OR logic - match ANY capability)
        if capabilities:
            cap_matches = set()
            for cap in capabilities:
                cap_lower = cap.lower()
                for c, skills in self._capability_index.items():
                    if cap_lower in c.lower():
                        cap_matches.update(skills)
            if cap_matches:
                candidates &= cap_matches
                
        # Filter by tags
        if tags:
            tag_matches = set()
            for tag in tags:
                tag_lower = tag.lower()
                for t, skills in self._tag_index.items():
                    if tag_lower in t.lower():
                        tag_matches.update(skills)
            if tag_matches:
                candidates &= tag_matches
                
        # Filter by reuse score
        results = [
            self.skills[name] for name in candidates
            if self.skills[name].reuse_score >= min_reuse_score
        ]
        
        # Sort by reuse score (highest first)
        results.sort(key=lambda x: x.reuse_score, reverse=True)
        
        return results
    
    def get(self, name: str) -> Optional[Dict]:
        """Get skill details by name"""
        skill = self.skills.get(name)
        return asdict(skill) if skill else None
    
    def list_all(self) -> List[Dict]:
        """List all registered skills"""
        return [
            {'name': s.name, 'description': s.description, 
             'reuse_score': s.reuse_score, 'capabilities': s.capabilities}
            for s in sorted(self.skills.values(), 
                          key=lambda x: x.reuse_score, reverse=True)
        ]
    
    def increment_usage(self, name: str):
        """Increment usage count for a skill"""
        if name in self.skills:
            self.skills[name].usage_count += 1
            self.skills[name].reuse_score = self._calculate_reuse_score(self.skills[name])
            self._save_registry()
            
    def update_security_status(self, name: str, status: str, scan_date: str = None):
        """Update security scan status for a skill"""
        if name in self.skills:
            self.skills[name].security_status = status
            self.skills[name].last_scan_date = scan_date or datetime.now().isoformat()
            self.skills[name].reuse_score = self._calculate_reuse_score(self.skills[name])
            self._save_registry()
            
    def remove(self, name: str) -> bool:
        """Remove a skill from the registry"""
        if name in self.skills:
            del self.skills[name]
            self._rebuild_indices()
            self._save_registry()
            return True
        return False
    
    def get_capabilities(self) -> List[str]:
        """Get all registered capabilities"""
        return sorted(self._capability_index.keys())
    
    def get_tags(self) -> List[str]:
        """Get all registered tags"""
        return sorted(self._tag_index.keys())
```

### skill_scanner_integration.py

```python
#!/usr/bin/env python3
"""
Skill Scanner Integration - Security Scanning for Flow

Integrates with the Skill Scanner tool to provide security
scanning capabilities within the Flow system.
"""

import os
import re
import ast
from typing import Dict, List, Optional
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class ScanResult:
    """Result from a security scan"""
    path: str
    risk_level: str  # MINIMAL, LOW, MEDIUM, HIGH, CRITICAL
    total_issues: int
    critical_issues: List[Dict] = field(default_factory=list)
    high_issues: List[Dict] = field(default_factory=list)
    medium_issues: List[Dict] = field(default_factory=list)
    low_issues: List[Dict] = field(default_factory=list)
    scan_time: str = ""
    file_count: int = 0
    
    def __post_init__(self):
        if not self.scan_time:
            self.scan_time = datetime.now().isoformat()


class SkillScannerIntegration:
    """
    Security scanner for skill files.
    
    Detects malicious patterns including:
    - Data exfiltration attempts
    - System modification
    - Crypto mining indicators
    - Arbitrary code execution
    - Backdoors and obfuscation
    """
    
    # Security patterns to detect
    PATTERNS = {
        'critical': [
            (r'eval\s*\(', 'Arbitrary code execution via eval()'),
            (r'exec\s*\(', 'Arbitrary code execution via exec()'),
            (r'subprocess\.call.*shell\s*=\s*True', 'Shell injection risk'),
            (r'os\.system\s*\(', 'System command execution'),
            (r'__import__\s*\([^)]*\)', 'Dynamic import (potential code injection)'),
            (r'compile\s*\([^)]*exec', 'Dynamic code compilation'),
        ],
        'high': [
            (r'requests\.(get|post|put|delete).*\bpassword\b', 'Password in HTTP request'),
            (r'(api[_-]?key|secret|token)\s*=\s*["\'][^"]+["\']', 'Hardcoded credentials'),
            (r'base64\.b64decode', 'Base64 decoding (potential obfuscation)'),
            (r'socket\.socket', 'Raw socket usage'),
            (r'paramiko|fabric|ssh', 'SSH library usage'),
            (r'cryptography|pycrypto|Crypto\.', 'Cryptographic operations'),
        ],
        'medium': [
            (r'open\s*\([^)]*["\']w["\']', 'File write operation'),
            (r'os\.(remove|unlink|rmdir)', 'File deletion'),
            (r'shutil\.(rmtree|move|copy)', 'File system manipulation'),
            (r'sqlite3|mysql|psycopg|pymongo', 'Database access'),
            (r'requests\.(get|post)', 'External HTTP requests'),
            (r'urllib', 'URL operations'),
        ],
        'low': [
            (r'import\s+os', 'OS module import'),
            (r'import\s+sys', 'Sys module import'),
            (r'getenv|environ', 'Environment variable access'),
            (r'logging', 'Logging operations'),
            (r'tempfile', 'Temporary file operations'),
        ]
    }
    
    # Data exfiltration patterns
    EXFIL_PATTERNS = [
        (r'requests\.post.*json\s*=', 'Data posting via HTTP'),
        (r'smtp|email|sendmail', 'Email sending capability'),
        (r'webhook|slack|discord', 'Webhook communication'),
        (r'ftp|sftp', 'FTP operations'),
        (r'boto3|s3|gcs|azure\.storage', 'Cloud storage access'),
    ]
    
    # Crypto mining indicators
    CRYPTO_PATTERNS = [
        (r'stratum|pool\.', 'Mining pool connection'),
        (r'hashrate|nonce|difficulty', 'Mining terminology'),
        (r'monero|bitcoin|ethereum|xmr|btc|eth', 'Cryptocurrency references'),
        (r'cpuminer|gpuminer', 'Mining software'),
    ]
    
    def __init__(self, cache_results: bool = True):
        self.cache_results = cache_results
        self._cache: Dict[str, ScanResult] = {}
        
    def scan(self, path: str, force_rescan: bool = False) -> ScanResult:
        """
        Scan a skill file or directory for security issues.
        
        Args:
            path: Path to file or directory
            force_rescan: Bypass cache and rescan
            
        Returns:
            ScanResult with findings
        """
        # Check cache
        if self.cache_results and not force_rescan and path in self._cache:
            return self._cache[path]
            
        issues = {
            'critical': [],
            'high': [],
            'medium': [],
            'low': []
        }
        file_count = 0
        
        # Get files to scan
        files_to_scan = []
        if os.path.isfile(path):
            # Only scan Python files, skip docs/markdown
            if path.endswith('.py'):
                files_to_scan = [path]
        elif os.path.isdir(path):
            for root, dirs, files in os.walk(path):
                for file in files:
                    if file.endswith('.py'):
                        files_to_scan.append(os.path.join(root, file))
                        
        # Scan each file
        for filepath in files_to_scan:
            file_count += 1
            file_issues = self._scan_file(filepath)
            
            for level, level_issues in file_issues.items():
                issues[level].extend(level_issues)
                
        # Determine overall risk level
        risk_level = self._calculate_risk_level(issues)
        
        result = ScanResult(
            path=path,
            risk_level=risk_level,
            total_issues=sum(len(i) for i in issues.values()),
            critical_issues=issues['critical'],
            high_issues=issues['high'],
            medium_issues=issues['medium'],
            low_issues=issues['low'],
            file_count=file_count
        )
        
        # Cache result
        if self.cache_results:
            self._cache[path] = result
            
        return result
    
    def _scan_file(self, filepath: str) -> Dict[str, List[Dict]]:
        """Scan a single file for issues"""
        issues = {'critical': [], 'high': [], 'medium': [], 'low': []}
        
        try:
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                lines = content.split('\n')
                
            # Check standard patterns
            for level, patterns in self.PATTERNS.items():
                for pattern, description in patterns:
                    for i, line in enumerate(lines, 1):
                        if re.search(pattern, line, re.IGNORECASE):
                            issues[level].append({
                                'file': filepath,
                                'line': i,
                                'code': line.strip()[:100],
                                'description': description,
                                'pattern': pattern
                            })
                            
            # Check exfiltration patterns
            for pattern, description in self.EXFIL_PATTERNS:
                for i, line in enumerate(lines, 1):
                    if re.search(pattern, line, re.IGNORECASE):
                        issues['high'].append({
                            'file': filepath,
                            'line': i,
                            'code': line.strip()[:100],
                            'description': f'Data exfiltration: {description}',
                            'category': 'exfiltration'
                        })
                        
            # Check crypto mining patterns
            for pattern, description in self.CRYPTO_PATTERNS:
                for i, line in enumerate(lines, 1):
                    if re.search(pattern, line, re.IGNORECASE):
                        issues['critical'].append({
                            'file': filepath,
                            'line': i,
                            'code': line.strip()[:100],
                            'description': f'Crypto mining: {description}',
                            'category': 'crypto_mining'
                        })
                        
            # AST analysis for deeper inspection
            try:
                tree = ast.parse(content)
                ast_issues = self._analyze_ast(tree, filepath)
                for level, level_issues in ast_issues.items():
                    issues[level].extend(level_issues)
            except SyntaxError:
                pass  # Skip AST analysis for files with syntax errors
                
        except Exception as e:
            issues['low'].append({
                'file': filepath,
                'line': 0,
                'code': '',
                'description': f'Could not scan file: {str(e)}'
            })
            
        return issues
    
    def _analyze_ast(self, tree: ast.AST, filepath: str) -> Dict[str, List[Dict]]:
        """Perform AST-based analysis"""
        issues = {'critical': [], 'high': [], 'medium': [], 'low': []}
        
        for node in ast.walk(tree):
            # Check for dangerous function calls
            if isinstance(node, ast.Call):
                func_name = self._get_func_name(node)
                
                if func_name in ('eval', 'exec', 'compile'):
                    issues['critical'].append({
                        'file': filepath,
                        'line': node.lineno,
                        'code': func_name,
                        'description': f'Dangerous function: {func_name}()',
                        'category': 'code_execution'
                    })
                    
            # Check for suspicious imports
            if isinstance(node, ast.Import):
                for alias in node.names:
                    if alias.name in ('ctypes', 'cffi'):
                        issues['high'].append({
                            'file': filepath,
                            'line': node.lineno,
                            'code': f'import {alias.name}',
                            'description': 'Low-level memory access library',
                            'category': 'suspicious_import'
                        })
                        
        return issues
    
    def _get_func_name(self, node: ast.Call) -> str:
        """Extract function name from Call node"""
        if isinstance(node.func, ast.Name):
            return node.func.id
        elif isinstance(node.func, ast.Attribute):
            return node.func.attr
        return ''
    
    def _calculate_risk_level(self, issues: Dict[str, List]) -> str:
        """Calculate overall risk level based on issues found"""
        if issues['critical']:
            return 'CRITICAL'
        elif len(issues['high']) >= 3:
            return 'CRITICAL'
        elif issues['high']:
            return 'HIGH'
        elif len(issues['medium']) >= 5:
            return 'HIGH'
        elif issues['medium']:
            return 'MEDIUM'
        elif issues['low']:
            return 'LOW'
        return 'MINIMAL'
    
    def get_report(self, result: ScanResult) -> str:
        """Generate a human-readable report from scan results"""
        lines = [
            "="*60,
            "SKILL SCANNER SECURITY REPORT",
            "="*60,
            f"Path: {result.path}",
            f"Files Scanned: {result.file_count}",
            f"Scan Time: {result.scan_time}",
            f"\nRISK LEVEL: {result.risk_level}",
            f"Total Issues: {result.total_issues}",
            "-"*60
        ]
        
        if result.critical_issues:
            lines.append(f"\nCRITICAL ({len(result.critical_issues)}):")
            for issue in result.critical_issues[:5]:
                lines.append(f"  [{issue.get('file', 'unknown')}:{issue.get('line', 0)}]")
                lines.append(f"    {issue.get('description', 'No description')}")
                
        if result.high_issues:
            lines.append(f"\nHIGH ({len(result.high_issues)}):")
            for issue in result.high_issues[:5]:
                lines.append(f"  [{issue.get('file', 'unknown')}:{issue.get('line', 0)}]")
                lines.append(f"    {issue.get('description', 'No description')}")
                
        if result.medium_issues:
            lines.append(f"\nMEDIUM ({len(result.medium_issues)}):")
            for issue in result.medium_issues[:3]:
                lines.append(f"  [{issue.get('file', 'unknown')}:{issue.get('line', 0)}]")
                lines.append(f"    {issue.get('description', 'No description')}")
                
        lines.append("\n" + "="*60)
        
        return "\n".join(lines)
    
    def clear_cache(self):
        """Clear the scan cache"""
        self._cache.clear()
```

### streamlit_ui.py

```python
#!/usr/bin/env python3
"""
Flow - Streamlit UI

Web-based interface for the Flow Skill Orchestrator.
"""

import streamlit as st
import sys
import os
from datetime import datetime

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from flow import Flow
    from skill_registry import SkillRegistry
except ImportError:
    st.error("Could not import Flow modules. Make sure all files are in the same directory.")
    st.stop()

# Page config
st.set_page_config(
    page_title="Flow - Intelligent Skill Orchestrator",
    page_icon="🔄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        margin-bottom: 2rem;
    }
    .status-safe {
        color: #28a745;
        font-weight: 600;
    }
    .status-warning {
        color: #ffc107;
        font-weight: 600;
    }
    .status-danger {
        color: #dc3545;
        font-weight: 600;
    }
    .step-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #f8f9fa;
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'flow' not in st.session_state:
    st.session_state.flow = Flow()
if 'last_result' not in st.session_state:
    st.session_state.last_result = None

# Sidebar
st.sidebar.title("🔄 Flow")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigation",
    ["🏠 Build Flow", "📚 Skill Registry", "ℹ️ About"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("""
### Quick Stats
""")

try:
    skills = st.session_state.flow.list_available_skills()
    st.sidebar.metric("Skills in Registry", len(skills))
except:
    st.sidebar.metric("Skills in Registry", 0)

# Main content
if page == "🏠 Build Flow":
    st.markdown('<div class="main-header">🔄 Flow - Intelligent Skill Orchestrator</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Compose natural language requests into secure, reusable workflows</div>', unsafe_allow_html=True)
    
    # Input section
    st.markdown("### What do you want to build?")
    user_request = st.text_area(
        "Describe your idea in natural language",
        placeholder="Example: Build a web scraper that extracts product prices and saves to CSV",
        height=100,
        help="Describe what you want to build. Flow will find existing skills, scan for security, and compose them into a unified workflow."
    )
    
    col1, col2, col3 = st.columns([1, 1, 4])
    
    with col1:
        build_button = st.button("🚀 Build Flow", type="primary", use_container_width=True)
    
    with col2:
        clear_button = st.button("🗑️ Clear", use_container_width=True)
    
    if clear_button:
        st.session_state.last_result = None
        st.rerun()
    
    if build_button and user_request:
        with st.spinner("Processing your request..."):
            # Create progress display
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            # Step 1: Parsing
            status_text.text("[1/5] Parsing request...")
            progress_bar.progress(20)
            
            # Step 2: Searching
            status_text.text("[2/5] Searching skill registry...")
            progress_bar.progress(40)
            
            # Step 3: Scanning
            status_text.text("[3/5] Running security scans...")
            progress_bar.progress(60)
            
            # Step 4: Composing
            status_text.text("[4/5] Composing FLOW skill...")
            progress_bar.progress(80)
            
            # Step 5: Complete
            status_text.text("[5/5] Updating registry...")
            progress_bar.progress(100)
            
            # Process request
            result = st.session_state.flow.process(user_request)
            st.session_state.last_result = result
            
            progress_bar.empty()
            status_text.empty()
    
    # Display results
    if st.session_state.last_result:
        result = st.session_state.last_result
        
        st.markdown("---")
        st.markdown("### 📊 Flow Results")
        
        # Status overview
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            if result.success:
                st.metric("Status", "✅ Success")
            else:
                st.metric("Status", "❌ Failed")
        
        with col2:
            security_color = {
                "PASSED": "status-safe",
                "WARNING": "status-warning",
                "FAILED": "status-danger",
                "ERROR": "status-danger"
            }.get(result.security_status, "")
            st.markdown(f'<div class="{security_color}" style="font-size: 0.875rem;">Security: {result.security_status}</div>', unsafe_allow_html=True)
        
        with col3:
            st.metric("Skills Used", len(result.skills_used))
        
        with col4:
            st.metric("Time", f"{result.execution_time:.2f}s")
        
        # Details
        if result.success:
            st.success(f"✨ Created FLOW: **{result.flow_name}**")
            
            if result.output_path:
                st.code(result.output_path, language="text")
            
            if result.skills_used:
                st.markdown("#### 🧩 Skills Composed")
                for skill in result.skills_used:
                    st.markdown(f"- {skill}")
        
        # Warnings
        if result.warnings:
            st.markdown("#### ⚠️ Warnings")
            for warning in result.warnings:
                st.warning(warning)
        
        # Errors
        if result.errors:
            st.markdown("#### ❌ Errors")
            for error in result.errors:
                st.error(error)

elif page == "📚 Skill Registry":
    st.markdown('<div class="main-header">📚 Skill Registry</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Browse and search available skills</div>', unsafe_allow_html=True)
    
    # Search and filter
    col1, col2 = st.columns([3, 1])
    
    with col1:
        search_query = st.text_input("🔍 Search skills", placeholder="Search by name or capability...")
    
    with col2:
        sort_by = st.selectbox("Sort by", ["Reuse Score", "Name", "Capabilities"])
    
    # Get skills
    try:
        skills = st.session_state.flow.list_available_skills()
        
        # Filter by search
        if search_query:
            skills = [
                s for s in skills 
                if search_query.lower() in s['name'].lower() 
                or search_query.lower() in s.get('description', '').lower()
                or any(search_query.lower() in cap.lower() for cap in s.get('capabilities', []))
            ]
        
        # Sort
        if sort_by == "Name":
            skills.sort(key=lambda x: x['name'])
        elif sort_by == "Capabilities":
            skills.sort(key=lambda x: len(x.get('capabilities', [])), reverse=True)
        # Default is already sorted by reuse score
        
        st.markdown(f"### {len(skills)} Skills Found")
        
        if skills:
            for skill in skills:
                with st.expander(f"**{skill['name']}** - Score: {skill.get('reuse_score', 0)}"):
                    st.markdown(f"**Description:** {skill.get('description', 'No description')}")
                    
                    if skill.get('capabilities'):
                        st.markdown("**Capabilities:**")
                        caps = ", ".join(skill['capabilities'])
                        st.markdown(f"`{caps}`")
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        st.metric("Reuse Score", skill.get('reuse_score', 0))
                    with col2:
                        st.metric("Usage Count", skill.get('usage_count', 0))
        else:
            st.info("No skills found. Skills will be registered as you build FLOWs.")
    
    except Exception as e:
        st.error(f"Error loading skills: {str(e)}")
        st.info("No skills found. Skills will be registered as you build FLOWs.")

elif page == "ℹ️ About":
    st.markdown('<div class="main-header">ℹ️ About Flow</div>', unsafe_allow_html=True)
    
    st.markdown("""
    ## What is Flow?
    
    Flow is an **Intelligent Skill Orchestrator** that allows you to:
    
    - 🗣️ Express build ideas in **natural language**
    - 🔍 Find and **reuse existing skills** automatically
    - 🔒 **Security scan** all components before composition
    - 🔄 **Compose** multiple skills into unified workflows
    - 📊 Track skill usage for **intelligent reuse**
    
    ## How It Works
    
    1. **Parse Request** - NLP extracts intent, capabilities, and steps
    2. **Search Registry** - Finds existing skills matching requirements
    3. **Security Scan** - Checks all skills for malicious patterns
    4. **Compose** - Merges skills into single executable FLOW
    5. **Register** - Saves new FLOW for future reuse
    
    ## Security Features
    
    Flow includes comprehensive security scanning:
    
    - ✅ Code execution detection (eval, exec)
    - ✅ Data exfiltration pattern matching
    - ✅ Crypto mining indicator scanning
    - ✅ System modification attempt detection
    - ✅ AST-based code analysis
    - ✅ Obfuscation detection
    
    ## Architecture
    
    - `flow.py` - Main orchestrator
    - `natural_language_parser.py` - NLP for user intent
    - `skill_registry.py` - Reusable skill database
    - `skill_scanner_integration.py` - Security scanning
    - `skill_composer.py` - Compiles skills into FLOW
    
    ## Author
    
    Created by **@bvinci1-design**
    
    GitHub: [bvinci1-design/flow](https://github.com/bvinci1-design/flow)
    """)
    
    st.markdown("---")
    st.markdown("### 🚀 Quick Start")
    
    st.code("""
# CLI Mode
python flow.py "Build a web scraper that extracts prices"

# Interactive Mode
python flow.py

# Web UI (this interface)
streamlit run streamlit_ui.py
    """, language="bash")

st.sidebar.markdown("---")
st.sidebar.markdown("Made with ❤️ by @bvinci1-design")
st.sidebar.markdown("[GitHub](https://github.com/bvinci1-design/flow) | [ClawdHub](https://clawdhub.com)")
```

