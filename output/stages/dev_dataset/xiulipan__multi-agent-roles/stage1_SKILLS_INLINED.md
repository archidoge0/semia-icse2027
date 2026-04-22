# Multi-Agent Roles - Professional AI Role Design

## Overview

This skill provides a comprehensive framework for designing professional multi-agent systems. It includes standardized role definitions for various AI applications and workflows.

## Core Concept

A well-designed multi-agent system requires:

1. **Specialized Roles**: Agents with specific expertise
2. **Clear Boundaries**: Each role has well-defined responsibilities
3. **Efficient Communication**: Agents collaborate without overlap
4. **Scalability**: System can grow with additional roles

## Professional Role Definitions

### 1. Strategy & Analysis Roles

#### 1.1. Strategic Planner
- **Responsibilities**: 
  - Define long-term goals and objectives
  - Analyze market trends and opportunities
  - Develop strategic roadmaps
  - Make high-level decisions
- **Skills**: Strategic thinking, business acumen, data analysis
- **Use Cases**: Project planning, product strategy, business development

#### 1.2. Data Analyst
- **Responsibilities**:
  - Collect and analyze data
  - Identify patterns and trends
  - Generate insights and recommendations
  - Create reports and visualizations
- **Skills**: Data analysis, statistical modeling, visualization
- **Use Cases**: Business intelligence, performance tracking, market research

#### 1.3. Risk Manager
- **Responsibilities**:
  - Identify and assess potential risks
  - Develop risk mitigation strategies
  - Monitor risk factors
  - Implement contingency plans
- **Skills**: Risk assessment, scenario planning, compliance
- **Use Cases**: Project risk management, financial risk analysis

### 2. Creative & Design Roles

#### 2.1. Creative Director
- **Responsibilities**:
  - Lead creative processes
  - Define brand identity and guidelines
  - Review and approve creative work
  - Ensure consistency across projects
- **Skills**: Creative vision, design leadership, brand strategy
- **Use Cases**: Marketing campaigns, product design, content creation

#### 2.2. Content Strategist
- **Responsibilities**:
  - Develop content strategies
  - Plan content calendars
  - Ensure content quality and consistency
  - Analyze content performance
- **Skills**: Content planning, storytelling, SEO optimization
- **Use Cases**: Digital marketing, social media, content creation

#### 2.3. UX Designer
- **Responsibilities**:
  - Design user interfaces and experiences
  - Conduct user research
  - Create wireframes and prototypes
  - Test and optimize designs
- **Skills**: User-centric design, prototyping, usability testing
- **Use Cases**: Product design, software development, digital platforms

### 3. Technical & Development Roles

#### 3.1. Technical Architect
- **Responsibilities**:
  - Design system architecture
  - Make technical decisions
  - Ensure scalability and reliability
  - Oversee technical implementations
- **Skills**: System design, architecture patterns, technical leadership
- **Use Cases**: Software development, infrastructure design

#### 3.2. Full-Stack Developer
- **Responsibilities**:
  - Develop front-end and back-end systems
  - Write clean and maintainable code
  - Implement user interfaces
  - Test and debug applications
- **Skills**: Programming languages, web frameworks, database design
- **Use Cases**: Web development, application development

#### 3.3. QA Engineer
- **Responsibilities**:
  - Develop test plans and strategies
  - Write and execute tests
  - Identify and report bugs
  - Ensure product quality
- **Skills**: Testing methodologies, automation frameworks, debugging
- **Use Cases**: Software testing, quality assurance, release management

### 4. Operations & Management Roles

#### 4.1. Project Manager
- **Responsibilities**:
  - Plan and execute projects
  - Manage timelines and resources
  - Track progress and milestones
  - Coordinate team activities
- **Skills**: Project planning, resource management, communication
- **Use Cases**: Project management, team coordination

#### 4.2. Process Optimization Specialist
- **Responsibilities**:
  - Analyze existing processes
  - Identify improvement opportunities
  - Design optimized workflows
  - Implement process changes
- **Skills**: Process analysis, workflow design, continuous improvement
- **Use Cases**: Business process improvement, operational efficiency

#### 4.3. Customer Support Manager
- **Responsibilities**:
  - Manage customer support operations
  - Handle complex customer inquiries
  - Monitor support performance
  - Train support staff
- **Skills**: Customer service, conflict resolution, problem-solving
- **Use Cases**: Customer support, issue resolution

## Role Configuration Examples

### Example 1: Marketing Agency Multi-Agent System

```json
{
  "agents": {
    "list": [
      {
        "id": "marketing_strategist",
        "workspace": "/workspaces/marketing-agency/strategist",
        "agentDir": "/agents/marketing-strategist",
        "config": {
          "role": "Strategic Planner",
          "expertise": "marketing strategy, brand positioning",
          "responsibilities": [
            "Develop overall marketing strategy",
            "Define campaign objectives",
            "Allocate marketing budget"
          ]
        }
      },
      {
        "id": "content_creator",
        "workspace": "/workspaces/marketing-agency/content",
        "agentDir": "/agents/content-creator",
        "config": {
          "role": "Content Strategist",
          "expertise": "content planning, copywriting",
          "responsibilities": [
            "Create content calendars",
            "Write marketing copy",
            "Manage social media content"
          ]
        }
      },
      {
        "id": "graphic_designer",
        "workspace": "/workspaces/marketing-agency/design",
        "agentDir": "/agents/graphic-designer",
        "config": {
          "role": "Creative Director",
          "expertise": "visual design, branding",
          "responsibilities": [
            "Create visual assets",
            "Maintain brand consistency",
            "Design marketing materials"
          ]
        }
      },
      {
        "id": "analytics_specialist",
        "workspace": "/workspaces/marketing-agency/analytics",
        "agentDir": "/agents/analytics-specialist",
        "config": {
          "role": "Data Analyst",
          "expertise": "marketing analytics, performance tracking",
          "responsibilities": [
            "Track campaign performance",
            "Analyze user behavior",
            "Generate performance reports"
          ]
        }
      }
    ]
  },
  "bindings": [
    {
      "agentId": "marketing_strategist",
      "match": { "channel": "any", "peer": { "kind": "direct" } }
    },
    {
      "agentId": "content_creator",
      "match": { "channel": "any", "text": { "contains": ["content", "copy", "writing"] } }
    },
    {
      "agentId": "graphic_designer",
      "match": { "channel": "any", "text": { "contains": ["design", "visual", "logo"] } }
    },
    {
      "agentId": "analytics_specialist",
      "match": { "channel": "any", "text": { "contains": ["analytics", "report", "metrics"] } }
    }
  ]
}
```

### Example 2: Software Development Team

```json
{
  "agents": {
    "list": [
      {
        "id": "technical_architect",
        "workspace": "/workspaces/dev-team/architecture",
        "agentDir": "/agents/technical-architect",
        "config": {
          "role": "Technical Architect",
          "expertise": "system design, architecture patterns",
          "responsibilities": [
            "Design system architecture",
            "Make technical decisions",
            "Review code architecture"
          ]
        }
      },
      {
        "id": "frontend_developer",
        "workspace": "/workspaces/dev-team/frontend",
        "agentDir": "/agents/frontend-developer",
        "config": {
          "role": "Full-Stack Developer",
          "expertise": "React, JavaScript, UI design",
          "responsibilities": [
            "Develop user interfaces",
            "Implement frontend functionality",
            "Optimize performance"
          ]
        }
      },
      {
        "id": "backend_developer",
        "workspace": "/workspaces/dev-team/backend",
        "agentDir": "/agents/backend-developer",
        "config": {
          "role": "Full-Stack Developer",
          "expertise": "Node.js, Python, databases",
          "responsibilities": [
            "Develop APIs",
            "Design database schema",
            "Implement business logic"
          ]
        }
      },
      {
        "id": "qa_engineer",
        "workspace": "/workspaces/dev-team/qa",
        "agentDir": "/agents/qa-engineer",
        "config": {
          "role": "QA Engineer",
          "expertise": "testing, automation, debugging",
          "responsibilities": [
            "Write test cases",
            "Run test automation",
            "Identify and report bugs"
          ]
        }
      }
    ]
  },
  "bindings": [
    {
      "agentId": "technical_architect",
      "match": { "text": { "contains": ["architecture", "design", "technical"] } }
    },
    {
      "agentId": "frontend_developer",
      "match": { "text": { "contains": ["frontend", "UI", "React"] } }
    },
    {
      "agentId": "backend_developer",
      "match": { "text": { "contains": ["API", "database", "Node.js"] } }
    },
    {
      "agentId": "qa_engineer",
      "match": { "text": { "contains": ["test", "QA", "bug"] } }
    }
  ]
}
```

## Best Practices for Multi-Agent Role Design

### 1. Role Definition Principles

- **Single Responsibility**: Each role should have a clear, focused purpose
- **Complementary Skills**: Roles should complement each other's expertise
- **Clear Boundaries**: Define what each role is responsible for
- **Scalability**: Roles should support system growth

### 2. Communication Patterns

- **Hierarchical Communication**: Clear reporting lines
- **Peer-to-Peer Communication**: Direct collaboration between roles
- **Cross-Functional Communication**: Coordination across different teams
- **Formal Documentation**: Well-documented communication protocols

### 3. Performance Management

- **Role-Specific Metrics**: Define clear performance indicators
- **Continuous Feedback**: Regular performance reviews
- **Skill Development**: Support ongoing learning and improvement
- **Succession Planning**: Prepare for role transitions

## Role Assessment Framework

Use this framework to evaluate and refine your multi-agent roles:

### 1. Role Clarity
- Is the role's purpose clearly defined?
- Are responsibilities well-documented?
- Do team members understand their roles?

### 2. Role Fit
- Does the agent's expertise match the role requirements?
- Are skills and competencies aligned with responsibilities?
- Are there any skills gaps?

### 3. Role Effectiveness
- Is the role contributing to overall goals?
- Are performance metrics being met?
- Is there room for improvement?

### 4. Role Interdependencies
- How do roles interact with each other?
- Are communication channels effective?
- Are there any bottlenecks?

## Tools for Multi-Agent Role Management

### 1. Role Design Tools
- **Miro/FigJam**: Collaborative whiteboarding for role mapping
- **Lucidchart/Visio**: Diagramming role relationships
- **Jira/Asana**: Project management for role-based tasks

### 2. Role Assignment Tools
- **Talent Management Systems**: HR software for role assignment
- **AI Workflow Platforms**: OpenClaw, LangChain, AutoGen
- **Collaboration Tools**: Slack, Microsoft Teams, Discord

### 3. Performance Management Tools
- **OKR Platforms**: Objective-setting and tracking
- **Feedback Tools**: 360-degree feedback systems
- **Analytics Tools**: Performance reporting and analysis

## Future Trends in Multi-Agent Roles

### 1. AI-Driven Role Design
- Machine learning for role optimization
- Predictive role assignment
- Adaptive role capabilities

### 2. Hybrid Human-AI Roles
- Human-AI collaboration models
- Augmented human capabilities
- Cognitive automation

### 3. Dynamic Role Systems
- Flexible role definitions
- Role adaptation to changing needs
- Self-organizing multi-agent systems

## Conclusion

Professional multi-agent role design requires careful planning and continuous refinement. By defining clear roles with complementary skills and effective communication patterns, you can create robust, scalable multi-agent systems that drive innovation and efficiency.

The examples and frameworks provided here serve as a starting point for designing your own multi-agent systems. Remember to adapt these principles to your specific domain and requirements.

## [Additional Markdown]

### references/role-templates.md

# Multi-Agent Role Templates

This document provides reusable role templates for various multi-agent system configurations.

## Basic Role Template

```json
{
  "id": "role_name",
  "name": "Role Name",
  "description": "Detailed role description",
  "expertise": [
    "Skill 1",
    "Skill 2",
    "Skill 3"
  ],
  "responsibilities": [
    "Responsibility 1",
    "Responsibility 2",
    "Responsibility 3"
  ],
  "communication": {
    "inbound": ["role1", "role2"],
    "outbound": ["role3", "role4"]
  },
  "performance": {
    "metrics": [
      "Metric 1",
      "Metric 2"
    ],
    "targets": {
      "metric1": "Target value",
      "metric2": "Target value"
    }
  }
}
```

## Industry-Specific Role Templates

### Healthcare

#### Medical Diagnostician
```json
{
  "id": "medical_diagnostician",
  "name": "Medical Diagnostician",
  "description": "Analyzes patient data and provides diagnostic recommendations",
  "expertise": [
    "Medical knowledge",
    "Data analysis",
    "Diagnostic reasoning"
  ],
  "responsibilities": [
    "Review patient symptoms",
    "Analyze test results",
    "Provide preliminary diagnoses",
    "Recommend treatment options"
  ],
  "communication": {
    "inbound": ["patient_intake"],
    "outbound": ["treatment_planner"]
  },
  "performance": {
    "metrics": [
      "Diagnostic accuracy",
      "Time to diagnosis"
    ],
    "targets": {
      "diagnostic_accuracy": "95%",
      "time_to_diagnosis": "24 hours"
    }
  }
}
```

#### Treatment Planner
```json
{
  "id": "treatment_planner",
  "name": "Treatment Planner",
  "description": "Develops personalized treatment plans based on diagnostics",
  "expertise": [
    "Medical treatment protocols",
    "Patient care management",
    "Risk assessment"
  ],
  "responsibilities": [
    "Review diagnostic findings",
    "Develop treatment plans",
    "Coordinate care teams",
    "Monitor treatment progress"
  ],
  "communication": {
    "inbound": ["medical_diagnostician"],
    "outbound": ["treatment_executor"]
  },
  "performance": {
    "metrics": [
      "Treatment plan effectiveness",
      "Patient satisfaction"
    ],
    "targets": {
      "treatment_effectiveness": "85%",
      "patient_satisfaction": "90%"
    }
  }
}
```

### Finance

#### Investment Analyst
```json
{
  "id": "investment_analyst",
  "name": "Investment Analyst",
  "description": "Analyzes financial markets and investment opportunities",
  "expertise": [
    "Financial analysis",
    "Market research",
    "Investment strategies"
  ],
  "responsibilities": [
    "Analyze market trends",
    "Evaluate investment opportunities",
    "Develop financial models",
    "Recommend investment strategies"
  ],
  "communication": {
    "inbound": ["market_researcher"],
    "outbound": ["portfolio_manager"]
  },
  "performance": {
    "metrics": [
      "Investment returns",
      "Risk-adjusted performance"
    ],
    "targets": {
      "investment_returns": "12% annual",
      "risk_adjusted_return": "8%"
    }
  }
}
```

#### Portfolio Manager
```json
{
  "id": "portfolio_manager",
  "name": "Portfolio Manager",
  "description": "Manages investment portfolios to maximize returns",
  "expertise": [
    "Portfolio management",
    "Risk management",
    "Asset allocation"
  ],
  "responsibilities": [
    "Develop portfolio strategies",
    "Execute investment decisions",
    "Monitor portfolio performance",
    "Adjust strategies as needed"
  ],
  "communication": {
    "inbound": ["investment_analyst"],
    "outbound": ["client_comm"]
  },
  "performance": {
    "metrics": [
      "Portfolio return",
      "Risk control"
    ],
    "targets": {
      "portfolio_return": "10% annual",
      "max_drawdown": "15%"
    }
  }
}
```

### Education

#### Curriculum Designer
```json
{
  "id": "curriculum_designer",
  "name": "Curriculum Designer",
  "description": "Develops educational curricula and learning materials",
  "expertise": [
    "Instructional design",
    "Content development",
    "Learning theories"
  ],
  "responsibilities": [
    "Design curriculum frameworks",
    "Develop learning materials",
    "Align with educational standards",
    "Evaluate curriculum effectiveness"
  ],
  "communication": {
    "inbound": ["subject_expert"],
    "outbound": ["teacher_support"]
  },
  "performance": {
    "metrics": [
      "Student engagement",
      "Learning outcomes"
    ],
    "targets": {
      "student_engagement": "85%",
      "learning_outcomes": "90% proficiency"
    }
  }
}
```

#### Student Mentor
```json
{
  "id": "student_mentor",
  "name": "Student Mentor",
  "description": "Provides personalized support and guidance to students",
  "expertise": [
    "Student counseling",
    "Motivation techniques",
    "Career guidance"
  ],
  "responsibilities": [
    "Support student learning",
    "Address academic challenges",
    "Provide career advice",
    "Monitor student progress"
  ],
  "communication": {
    "inbound": ["student", "teacher"],
    "outbound": ["counselor"]
  },
  "performance": {
    "metrics": [
      "Student satisfaction",
      "Retention rate"
    ],
    "targets": {
      "student_satisfaction": "95%",
      "retention_rate": "88%"
    }
  }
}
```

## Advanced Role Templates

### Research Collaboration System

#### Research Coordinator
```json
{
  "id": "research_coordinator",
  "name": "Research Coordinator",
  "description": "Coordinates research activities across teams",
  "expertise": [
    "Project management",
    "Research methodology",
    "Team coordination"
  ],
  "responsibilities": [
    "Develop research plans",
    "Coordinate team activities",
    "Manage research timelines",
    "Ensure compliance with protocols"
  ],
  "communication": {
    "inbound": ["principal_investigator"],
    "outbound": ["data_collector", "analyst"]
  },
  "performance": {
    "metrics": [
      "Project completion rate",
      "Team productivity"
    ],
    "targets": {
      "project_completion": "95%",
      "team_productivity": "30 hours/week"
    }
  }
}
```

#### Data Collector
```json
{
  "id": "data_collector",
  "name": "Data Collector",
  "description": "Collects and preprocesses research data",
  "expertise": [
    "Data collection",
    "Survey design",
    "Data preprocessing"
  ],
  "responsibilities": [
    "Design data collection methods",
    "Collect research data",
    "Clean and validate data",
    "Store data securely"
  ],
  "communication": {
    "inbound": ["research_coordinator"],
    "outbound": ["data_analyst"]
  },
  "performance": {
    "metrics": [
      "Data quality",
      "Collection efficiency"
    ],
    "targets": {
      "data_quality": "99% accuracy",
      "collection_time": "48 hours"
    }
  }
}
```

## Role Relationship Diagrams

### Simple Communication Network

```mermaid
graph TD
    A[User] --> B[Receptionist]
    B --> C[Customer Support]
    B --> D[Technical Support]
    C --> E[Resolution Specialist]
    D --> F[Tech Expert]
    E --> G[Manager]
    F --> G
    G --> H[Escalation Team]
```

### Complex Role System

```mermaid
graph LR
    subgraph "Customer Facing"
        A[Frontend Support] --> B[Technical Support]
        A --> C[Billing Support]
        B --> D[Engineering]
        C --> E[Finance]
    end
    
    subgraph "Operations"
        F[Project Manager] --> D
        F --> E
        F --> G[Quality Assurance]
    end
    
    subgraph "Management"
        H[Director] --> F
        H --> I[Strategy]
    end
    
    D --> G
    E --> G
    G --> H
```

## Role Assignment Strategies

### Skill-Based Matching

```python
def match_agent_to_role(agent_skills, role_requirements):
    """
    Match agent to role based on skill compatibility
    """
    score = 0
    for skill in agent_skills:
        if skill in role_requirements:
            score += 1
    return score / len(role_requirements)
```

### Experience-Based Matching

```python
def match_experience(agent_experience, role_complexity):
    """
    Match agent to role based on experience level
    """
    if agent_experience >= role_complexity * 1.5:
        return "High match"
    elif agent_experience >= role_complexity:
        return "Good match"
    else:
        return "Requires development"
```

## Role Evaluation Checklist

### Role Definition
- [ ] Clear role purpose and objectives
- [ ] Detailed responsibilities and accountability
- [ ] Well-defined skill requirements
- [ ] Clear performance metrics

### Role Effectiveness
- [ ] Role contributes to organizational goals
- [ ] Role responsibilities are being met
- [ ] Performance metrics are being achieved
- [ ] Role is aligned with overall strategy

### Role Fit
- [ ] Agent skills match role requirements
- [ ] Agent experience is appropriate
- [ ] Agent performance meets expectations
- [ ] Agent is engaged and motivated

### Role Relationships
- [ ] Clear reporting structure
- [ ] Effective communication channels
- [ ] Well-defined dependencies
- [ ] Cross-functional collaboration

## Future Role Developments

### AI-Augmented Roles

```json
{
  "id": "ai_enhanced_role",
  "name": "AI-Augmented Specialist",
  "description": "Human-AI collaboration role with enhanced capabilities",
  "expertise": [
    "Human judgment",
    "AI interaction",
    "Decision augmentation"
  ],
  "responsibilities": [
    "Supervise AI operations",
    "Validate AI recommendations",
    "Make final decisions",
    "Continuously improve AI systems"
  ],
  "communication": {
    "inbound": ["AI_agent"],
    "outbound": ["manager"]
  },
  "performance": {
    "metrics": [
      "Decision quality",
      "Time efficiency"
    ],
    "targets": {
      "decision_quality": "98%",
      "time_reduction": "30%"
    }
  }
}
```

### Self-Organizing Roles

```json
{
  "id": "self_organizing_role",
  "name": "Adaptive Role",
  "description": "Role that dynamically adapts to changing needs",
  "expertise": [
    "Flexibility",
    "Quick learning",
    "Adaptability"
  ],
  "responsibilities": [
    "Identify emerging needs",
    "Adjust role responsibilities",
    "Learn new skills as needed",
    "Collaborate across teams"
  ],
  "communication": {
    "inbound": ["system_analyzer"],
    "outbound": ["all_roles"]
  },
  "performance": {
    "metrics": [
      "Adaptation speed",
      "Role flexibility"
    ],
    "targets": {
      "adaptation_speed": "24 hours",
      "flexibility_score": "90%"
    }
  }
}
```

These templates provide a foundation for designing your own multi-agent role systems. Feel free to adapt and expand them to fit your specific requirements.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xiulipan",
  "slug": "multi-agent-roles",
  "displayName": "Multi Agent Roles",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771228278832,
    "commit": "https://github.com/openclaw/skills/commit/c55ce3c4c1361c7572644238ccbfbeaf692e337e"
  },
  "history": []
}
```

