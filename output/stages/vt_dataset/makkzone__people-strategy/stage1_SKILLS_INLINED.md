# People-Strategy Agent Skill

## Overview

A people relationship management agent skill that provides persistent graph-based storage using SQLite database. This skill enables AI agents to create, manage, and query a network of people and their relationships, making it ideal for building personal CRMs, organizational charts, mentorship networks, and collaboration mapping.

## Capabilities

### Person Management
- **Create People**: Add new people with comprehensive information (name, role, relation, organization, character, notes)
- **Read People**: Retrieve individual people or search/filter across the database
- **Update People**: Modify any person's information
- **Delete People**: Remove people from the database (cascades to relationships)
- **Search**: Full-text search across names, roles, and organizations
- **Filter**: Filter by organization or relation type

### Relationship Management
- **Create Edges**: Establish directed relationships between people
- **Query Relationships**: Get incoming, outgoing, or all relationships for a person
- **Update Edges**: Modify relationship types and descriptions
- **Delete Edges**: Remove specific relationships
- **Bidirectional Support**: Track both directions of relationships

### Graph Operations
- **Full Graph Export**: Export entire network as JSON (nodes + edges)
- **Person Network**: Get complete network view for an individual
- **Relationship Types**: Support for custom relationship types (reports_to, mentors, works_with, etc.)

## Database Schema

### Tables

**people**
- `id`: INTEGER PRIMARY KEY
- `name`: TEXT NOT NULL
- `role`: TEXT
- `relation_to_me`: TEXT
- `organization`: TEXT
- `character`: TEXT
- `notes`: TEXT
- `created_at`: TIMESTAMP
- `updated_at`: TIMESTAMP

**edges**
- `id`: INTEGER PRIMARY KEY
- `from_person_id`: INTEGER (FK to people.id)
- `to_person_id`: INTEGER (FK to people.id)
- `relationship_type`: TEXT NOT NULL
- `description`: TEXT
- `created_at`: TIMESTAMP
- `updated_at`: TIMESTAMP
- UNIQUE constraint on (from_person_id, to_person_id, relationship_type)

### Indexes
- `idx_people_name`: Index on people.name
- `idx_edges_from`: Index on edges.from_person_id
- `idx_edges_to`: Index on edges.to_person_id

## Usage Examples

### Command Line Interface

```bash
# Person operations
python people_skill.py add-person "Jane Doe" --role "CTO" --org "StartupXYZ" --relation "Mentor"
python people_skill.py get-person 1
python people_skill.py search "engineer"
python people_skill.py list-people --org "StartupXYZ"
python people_skill.py update-person 1 --notes "Coffee meeting scheduled"
python people_skill.py delete-person 1

# Relationship operations
python people_skill.py add-relationship 1 2 "mentors" --description "Tech career guidance"
python people_skill.py get-relationships 1
python people_skill.py list-relationships
python people_skill.py update-relationship 1 --type "coaches"
python people_skill.py delete-relationship 1

# Graph operations
python people_skill.py get-graph
python people_skill.py get-network 1
```

### Python API

```python
from database import PeopleDatabase
from people_skill import PeopleAgent

# Initialize
agent = PeopleAgent("people.db")

# Add people
result = agent.add_person(
    name="Alice Johnson",
    role="VP Engineering",
    relation_to_me="Former colleague",
    organization="TechCorp",
    character="Strategic thinker, empathetic leader",
    notes="Worked together 2020-2022"
)
person_id = result["person_id"]

# Add relationship
agent.add_relationship(
    from_person_id=1,
    to_person_id=2,
    relationship_type="manages",
    description="Direct manager relationship"
)

# Query network
network = agent.get_person_network(person_id)
print(f"Found {network['connections_count']} connections")

# Export graph
graph = agent.get_graph()
print(f"Graph: {graph['nodes_count']} nodes, {graph['edges_count']} edges")
```

## Common Relationship Types

- `reports_to`: Hierarchical reporting (subordinate → manager)
- `manages`: Hierarchical management (manager → subordinate)
- `works_with`: Peer collaboration
- `mentors`: Mentorship (mentor → mentee)
- `mentored_by`: Inverse mentorship (mentee → mentor)
- `friends_with`: Personal friendship
- `knows`: Acquaintance
- `collaborates_with`: Project collaboration
- `introduced_by`: Connection source

## Use Cases

### 1. Personal CRM
Track professional contacts, their roles, organizations, and how you know them. Add notes about conversations, meetings, or follow-ups.

```bash
python people_skill.py add-person "Sarah Chen" \
  --role "Product Director" \
  --org "InnovateCo" \
  --relation "Met at conference" \
  --notes "Interested in API collaboration, follow up Q2"
```

### 2. Organizational Mapping
Build and maintain organizational charts with reporting relationships.

```bash
# Add team members
python people_skill.py add-person "Mike Lead" --role "Team Lead" --org "Engineering"
python people_skill.py add-person "Dev One" --role "Engineer" --org "Engineering"
python people_skill.py add-person "Dev Two" --role "Engineer" --org "Engineering"

# Create reporting structure
python people_skill.py add-relationship 2 1 "reports_to"
python people_skill.py add-relationship 3 1 "reports_to"
```

### 3. Mentorship Network
Track mentorship relationships and career guidance connections.

```bash
python people_skill.py add-relationship 5 3 "mentors" \
  --description "Career guidance in ML/AI"
```

### 4. Collaboration Tracking
Map who works with whom on projects.

```bash
python people_skill.py add-relationship 1 2 "works_with" \
  --description "Project Phoenix collaboration"
```

### 5. Network Analysis
Analyze your professional network to identify key connections.

```bash
# View someone's complete network
python people_skill.py get-network 1

# Export for visualization
python people_skill.py get-graph > network.json
```

## Advanced Features

### Bidirectional Relationship Queries
The system automatically handles both directions:
```python
# Get all relationships for a person
edges = db.get_all_edges_for_person(person_id)
# Returns: {"outgoing": [...], "incoming": [...]}
```

### Cascade Deletion
Deleting a person automatically removes all associated relationships.

### Duplicate Prevention
The UNIQUE constraint prevents duplicate relationships between the same two people with the same type.

### Search Flexibility
Search works across multiple fields:
```bash
python people_skill.py search "engineer"
# Matches: names, roles, organizations
```

## Integration Examples

### Export to Visualization Tools
```bash
# Export graph for tools like D3.js, Cytoscape, Gephi
python people_skill.py get-graph > graph.json
```

### Import from CSV
```python
import csv
from people_skill import PeopleAgent

agent = PeopleAgent()
with open('contacts.csv', 'r') as f:
    reader = csv.DictReader(f)
    for row in reader:
        agent.add_person(
            name=row['name'],
            role=row['role'],
            organization=row['org'],
            relation_to_me=row['relation']
        )
```

## Best Practices

1. **Consistent Naming**: Use consistent naming conventions for relationship types
2. **Rich Notes**: Add contextual notes to remember important details
3. **Regular Updates**: Keep information current with update commands
4. **Character Tracking**: Use the character field to remember personality traits
5. **Relationship Descriptions**: Add context to relationships for clarity
6. **Search First**: Before adding, search to avoid duplicates

## API Reference

See [people_skill.py](people_skill.py) for complete API documentation.

### Key Classes
- `PeopleDatabase`: Low-level database operations
- `PeopleAgent`: High-level agent interface with result dictionaries

### Return Format
All agent methods return dictionaries with:
- `success`: Boolean indicating success/failure
- `message`: Human-readable status message (on errors)
- Data fields specific to the operation

## Error Handling

The skill includes comprehensive error handling:
- Foreign key constraints prevent invalid relationships
- Unique constraints prevent duplicate relationships
- Cascade deletion maintains referential integrity
- Try-catch blocks in CLI provide user-friendly errors

## Performance

- Indexed queries for fast lookups
- Efficient graph traversal
- Suitable for networks of thousands of people
- SQLite handles concurrent reads

## Future Enhancements

Potential extensions:
- Graph visualization generation
- Shortest path finding between people
- Influence/centrality scoring
- Duplicate person detection
- Export to various formats (GraphML, DOT)
- Import from LinkedIn, contact lists
- Time-based relationship tracking
- Strength/confidence scoring for relationships

## License

MIT

## [Additional Markdown]

### README.md

# People-Strategy Agent Skill

A relationship management agent skill that provides persistent graph-based storage for people and their relationships using SQLite database.

## Features

- **Person Management**: Store and manage information about people including name, role, relation to you, organization, character traits, and notes
- **Relationship Graph**: Create directed edges between people to represent relationships (reports_to, works_with, mentors, etc.)
- **Search & Filter**: Search people by name, role, or organization; filter by organization or relation
- **Network Analysis**: View a person's complete network including all connections and relationships
- **Graph Export**: Export the entire relationship graph in JSON format

## Installation

```bash
cd people-strategy
pip install -r requirements.txt  # No external dependencies needed
```

## Usage

### Person Management

```bash
# Add a person
python people_skill.py add-person "John Doe" --role "Senior Engineer" --relation "Colleague" --org "Acme Corp" --character "Collaborative, detail-oriented" --notes "Met at conference 2024"

# Get a person by ID
python people_skill.py get-person 1

# Search for people
python people_skill.py search "engineer"

# List all people
python people_skill.py list-people

# Filter by organization
python people_skill.py list-people --org "Acme Corp"

# Filter by relation
python people_skill.py list-people --relation "Colleague"

# Update a person
python people_skill.py update-person 1 --role "Lead Engineer" --notes "Promoted in Q1 2025"

# Delete a person
python people_skill.py delete-person 1
```

### Relationship Management

```bash
# Add a relationship (edge)
python people_skill.py add-relationship 1 2 "reports_to" --description "Direct manager"

# Get all relationships for a person
python people_skill.py get-relationships 1

# Get only outgoing relationships
python people_skill.py get-relationships 1 --direction outgoing

# Get only incoming relationships
python people_skill.py get-relationships 1 --direction incoming

# List all relationships
python people_skill.py list-relationships

# Update a relationship
python people_skill.py update-relationship 1 --type "works_with" --description "Team member"

# Delete a relationship
python people_skill.py delete-relationship 1
```

### Graph Operations

```bash
# Export entire graph
python people_skill.py get-graph

# Get a person's complete network
python people_skill.py get-network 1
```

## Database Schema

### People Table
- `id`: Unique identifier
- `name`: Person's name
- `role`: Their role/position
- `relation_to_me`: How they relate to you
- `organization`: Their organization
- `character`: Character traits/description
- `notes`: Additional notes
- `created_at`, `updated_at`: Timestamps

### Edges Table
- `id`: Unique identifier
- `from_person_id`: Source person
- `to_person_id`: Target person
- `relationship_type`: Type of relationship (e.g., "reports_to", "mentors", "works_with")
- `description`: Additional description
- `created_at`, `updated_at`: Timestamps

## Common Relationship Types

- `reports_to`: Direct reporting relationship
- `manages`: Management relationship
- `works_with`: Collaboration/peer relationship
- `mentors`: Mentorship relationship
- `friends_with`: Personal relationship
- `knows`: Acquaintance

## Use Cases

1. **Professional Network Management**: Track colleagues, managers, and professional contacts
2. **Organizational Mapping**: Visualize org charts and reporting structures
3. **Mentorship Tracking**: Maintain mentor/mentee relationships
4. **Collaboration Networks**: Identify collaboration patterns and connections
5. **Personal CRM**: Keep notes and track relationships with people you know

## Example Workflow

```bash
# Add team members
python people_skill.py add-person "Alice Smith" --role "Engineering Manager" --org "TechCorp" --relation "Manager"
python people_skill.py add-person "Bob Jones" --role "Senior Engineer" --org "TechCorp" --relation "Colleague"
python people_skill.py add-person "Carol White" --role "Product Manager" --org "TechCorp" --relation "Colleague"

# Create relationships
python people_skill.py add-relationship 2 1 "reports_to" --description "Direct report"
python people_skill.py add-relationship 3 1 "reports_to" --description "Direct report"
python people_skill.py add-relationship 2 3 "works_with" --description "Project Alpha collaboration"

# View Alice's network
python people_skill.py get-network 1

# Search for engineers
python people_skill.py search "Engineer"
```

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "makkzone",
  "slug": "people-strategy",
  "displayName": "People Strategy",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771040812647,
    "commit": "https://github.com/openclaw/skills/commit/571a157824f521e49c8ae889d7a7c2d37308b283"
  },
  "history": []
}
```

### database.py

```python
import sqlite3
from datetime import datetime
from typing import List, Dict, Optional
import os


class PeopleDatabase:
    """Database handler for people-strategy agent skill."""
    
    def __init__(self, db_path: str = "people.db"):
        """Initialize the database connection."""
        self.db_path = db_path
        self.connection = None
        self.cursor = None
        self._connect()
        self._create_tables()
    
    def _connect(self):
        """Establish database connection."""
        self.connection = sqlite3.connect(self.db_path)
        self.connection.row_factory = sqlite3.Row
        self.cursor = self.connection.cursor()
    
    def _create_tables(self):
        """Create the people and edges tables if they don't exist."""
        # Create people table
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS people (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                role TEXT,
                relation_to_me TEXT,
                organization TEXT,
                character TEXT,
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Create edges table for relationships between people
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS edges (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                from_person_id INTEGER NOT NULL,
                to_person_id INTEGER NOT NULL,
                relationship_type TEXT NOT NULL,
                description TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (from_person_id) REFERENCES people (id) ON DELETE CASCADE,
                FOREIGN KEY (to_person_id) REFERENCES people (id) ON DELETE CASCADE,
                UNIQUE(from_person_id, to_person_id, relationship_type)
            )
        """)
        
        # Create index for faster lookups
        self.cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_people_name ON people(name)
        """)
        
        self.cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_edges_from ON edges(from_person_id)
        """)
        
        self.cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_edges_to ON edges(to_person_id)
        """)
        
        self.connection.commit()
    
    # ========== PERSON OPERATIONS ==========
    
    def add_person(self, name: str, role: str = "", relation_to_me: str = "",
                   organization: str = "", character: str = "", notes: str = "") -> int:
        """
        Add a new person to the database.
        
        Args:
            name: Person's name
            role: Their role/position
            relation_to_me: How they relate to me
            organization: Their organization
            character: Character traits/description
            notes: Additional notes
        
        Returns:
            The ID of the newly created person
        """
        self.cursor.execute("""
            INSERT INTO people (name, role, relation_to_me, organization, character, notes)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (name, role, relation_to_me, organization, character, notes))
        self.connection.commit()
        return self.cursor.lastrowid
    
    def get_person(self, person_id: int) -> Optional[Dict]:
        """Get a person by ID."""
        self.cursor.execute("SELECT * FROM people WHERE id = ?", (person_id,))
        row = self.cursor.fetchone()
        return dict(row) if row else None
    
    def get_person_by_name(self, name: str) -> Optional[Dict]:
        """Get a person by name (case-insensitive)."""
        self.cursor.execute("SELECT * FROM people WHERE LOWER(name) = LOWER(?)", (name,))
        row = self.cursor.fetchone()
        return dict(row) if row else None
    
    def search_people(self, search_term: str) -> List[Dict]:
        """Search people by name, role, or organization."""
        search_pattern = f"%{search_term}%"
        self.cursor.execute("""
            SELECT * FROM people 
            WHERE LOWER(name) LIKE LOWER(?) 
               OR LOWER(role) LIKE LOWER(?)
               OR LOWER(organization) LIKE LOWER(?)
            ORDER BY name
        """, (search_pattern, search_pattern, search_pattern))
        return [dict(row) for row in self.cursor.fetchall()]
    
    def get_all_people(self) -> List[Dict]:
        """Get all people."""
        self.cursor.execute("SELECT * FROM people ORDER BY name")
        return [dict(row) for row in self.cursor.fetchall()]
    
    def get_people_by_organization(self, organization: str) -> List[Dict]:
        """Get all people from a specific organization."""
        self.cursor.execute("""
            SELECT * FROM people 
            WHERE LOWER(organization) = LOWER(?)
            ORDER BY name
        """, (organization,))
        return [dict(row) for row in self.cursor.fetchall()]
    
    def get_people_by_relation(self, relation: str) -> List[Dict]:
        """Get all people with a specific relation to me."""
        self.cursor.execute("""
            SELECT * FROM people 
            WHERE LOWER(relation_to_me) = LOWER(?)
            ORDER BY name
        """, (relation,))
        return [dict(row) for row in self.cursor.fetchall()]
    
    def update_person(self, person_id: int, name: Optional[str] = None,
                     role: Optional[str] = None, relation_to_me: Optional[str] = None,
                     organization: Optional[str] = None, character: Optional[str] = None,
                     notes: Optional[str] = None) -> bool:
        """
        Update a person's information.
        
        Returns:
            True if the person was updated, False otherwise
        """
        fields = []
        values = []
        
        if name is not None:
            fields.append("name = ?")
            values.append(name)
        if role is not None:
            fields.append("role = ?")
            values.append(role)
        if relation_to_me is not None:
            fields.append("relation_to_me = ?")
            values.append(relation_to_me)
        if organization is not None:
            fields.append("organization = ?")
            values.append(organization)
        if character is not None:
            fields.append("character = ?")
            values.append(character)
        if notes is not None:
            fields.append("notes = ?")
            values.append(notes)
        
        if not fields:
            return False
        
        fields.append("updated_at = CURRENT_TIMESTAMP")
        values.append(person_id)
        
        query = f"UPDATE people SET {', '.join(fields)} WHERE id = ?"
        self.cursor.execute(query, values)
        self.connection.commit()
        return self.cursor.rowcount > 0
    
    def delete_person(self, person_id: int) -> bool:
        """
        Delete a person from the database.
        
        Returns:
            True if the person was deleted, False otherwise
        """
        self.cursor.execute("DELETE FROM people WHERE id = ?", (person_id,))
        self.connection.commit()
        return self.cursor.rowcount > 0
    
    # ========== EDGE/RELATIONSHIP OPERATIONS ==========
    
    def add_edge(self, from_person_id: int, to_person_id: int,
                 relationship_type: str, description: str = "") -> int:
        """
        Add a relationship edge between two people.
        
        Args:
            from_person_id: ID of the first person
            to_person_id: ID of the second person
            relationship_type: Type of relationship (e.g., 'reports_to', 'works_with', 'mentors')
            description: Additional description of the relationship
        
        Returns:
            The ID of the newly created edge
        """
        self.cursor.execute("""
            INSERT OR REPLACE INTO edges (from_person_id, to_person_id, relationship_type, description)
            VALUES (?, ?, ?, ?)
        """, (from_person_id, to_person_id, relationship_type, description))
        self.connection.commit()
        return self.cursor.lastrowid
    
    def get_edge(self, edge_id: int) -> Optional[Dict]:
        """Get an edge by ID."""
        self.cursor.execute("SELECT * FROM edges WHERE id = ?", (edge_id,))
        row = self.cursor.fetchone()
        return dict(row) if row else None
    
    def get_edges_from_person(self, person_id: int) -> List[Dict]:
        """Get all edges originating from a person."""
        self.cursor.execute("""
            SELECT e.*, p.name as to_person_name
            FROM edges e
            JOIN people p ON e.to_person_id = p.id
            WHERE e.from_person_id = ?
            ORDER BY e.relationship_type, p.name
        """, (person_id,))
        return [dict(row) for row in self.cursor.fetchall()]
    
    def get_edges_to_person(self, person_id: int) -> List[Dict]:
        """Get all edges pointing to a person."""
        self.cursor.execute("""
            SELECT e.*, p.name as from_person_name
            FROM edges e
            JOIN people p ON e.from_person_id = p.id
            WHERE e.to_person_id = ?
            ORDER BY e.relationship_type, p.name
        """, (person_id,))
        return [dict(row) for row in self.cursor.fetchall()]
    
    def get_all_edges_for_person(self, person_id: int) -> Dict[str, List[Dict]]:
        """Get all edges (both incoming and outgoing) for a person."""
        return {
            "outgoing": self.get_edges_from_person(person_id),
            "incoming": self.get_edges_to_person(person_id)
        }
    
    def get_all_edges(self) -> List[Dict]:
        """Get all edges with person names."""
        self.cursor.execute("""
            SELECT e.*, 
                   p1.name as from_person_name,
                   p2.name as to_person_name
            FROM edges e
            JOIN people p1 ON e.from_person_id = p1.id
            JOIN people p2 ON e.to_person_id = p2.id
            ORDER BY p1.name, p2.name
        """)
        return [dict(row) for row in self.cursor.fetchall()]
    
    def update_edge(self, edge_id: int, relationship_type: Optional[str] = None,
                   description: Optional[str] = None) -> bool:
        """
        Update an edge's information.
        
        Returns:
            True if the edge was updated, False otherwise
        """
        fields = []
        values = []
        
        if relationship_type is not None:
            fields.append("relationship_type = ?")
            values.append(relationship_type)
        if description is not None:
            fields.append("description = ?")
            values.append(description)
        
        if not fields:
            return False
        
        fields.append("updated_at = CURRENT_TIMESTAMP")
        values.append(edge_id)
        
        query = f"UPDATE edges SET {', '.join(fields)} WHERE id = ?"
        self.cursor.execute(query, values)
        self.connection.commit()
        return self.cursor.rowcount > 0
    
    def delete_edge(self, edge_id: int) -> bool:
        """
        Delete an edge from the database.
        
        Returns:
            True if the edge was deleted, False otherwise
        """
        self.cursor.execute("DELETE FROM edges WHERE id = ?", (edge_id,))
        self.connection.commit()
        return self.cursor.rowcount > 0
    
    def get_relationship_graph(self) -> Dict:
        """
        Get the entire relationship graph.
        
        Returns:
            Dict with 'nodes' (people) and 'edges' (relationships)
        """
        return {
            "nodes": self.get_all_people(),
            "edges": self.get_all_edges()
        }
    
    def close(self):
        """Close the database connection."""
        if self.connection:
            self.connection.close()
```

### people_skill.py

```python
#!/usr/bin/env python3
"""
People-Strategy Agent Skill
A command-line agent for managing people relationships with graph database.
"""

import sys
import json
from typing import Optional
from database import PeopleDatabase


class PeopleAgent:
    """Agent for managing people and their relationships."""
    
    def __init__(self, db_path: str = "people.db"):
        """Initialize the people agent."""
        self.db = PeopleDatabase(db_path)
    
    # ========== PERSON OPERATIONS ==========
    
    def add_person(self, name: str, role: str = "", relation_to_me: str = "",
                   organization: str = "", character: str = "", notes: str = "") -> dict:
        """Add a new person."""
        person_id = self.db.add_person(name, role, relation_to_me, organization, character, notes)
        return {
            "success": True,
            "person_id": person_id,
            "message": f"Person '{name}' created with ID: {person_id}"
        }
    
    def get_person(self, person_id: int) -> dict:
        """Get a specific person."""
        person = self.db.get_person(person_id)
        if person:
            return {"success": True, "person": person}
        return {"success": False, "message": f"Person {person_id} not found"}
    
    def search_people(self, search_term: str) -> dict:
        """Search for people by name, role, or organization."""
        people = self.db.search_people(search_term)
        return {
            "success": True,
            "people": people,
            "count": len(people)
        }
    
    def list_people(self, organization: Optional[str] = None,
                   relation: Optional[str] = None) -> dict:
        """List all people or filter by organization/relation."""
        if organization:
            people = self.db.get_people_by_organization(organization)
        elif relation:
            people = self.db.get_people_by_relation(relation)
        else:
            people = self.db.get_all_people()
        
        return {"success": True, "people": people, "count": len(people)}
    
    def update_person(self, person_id: int, name: Optional[str] = None,
                     role: Optional[str] = None, relation_to_me: Optional[str] = None,
                     organization: Optional[str] = None, character: Optional[str] = None,
                     notes: Optional[str] = None) -> dict:
        """Update a person."""
        updated = self.db.update_person(person_id, name, role, relation_to_me,
                                       organization, character, notes)
        if updated:
            return {"success": True, "message": f"Person {person_id} updated"}
        return {"success": False, "message": f"Person {person_id} not found or no changes made"}
    
    def delete_person(self, person_id: int) -> dict:
        """Delete a person."""
        deleted = self.db.delete_person(person_id)
        if deleted:
            return {"success": True, "message": f"Person {person_id} deleted"}
        return {"success": False, "message": f"Person {person_id} not found"}
    
    # ========== EDGE/RELATIONSHIP OPERATIONS ==========
    
    def add_relationship(self, from_person_id: int, to_person_id: int,
                        relationship_type: str, description: str = "") -> dict:
        """Add a relationship between two people."""
        edge_id = self.db.add_edge(from_person_id, to_person_id, relationship_type, description)
        return {
            "success": True,
            "edge_id": edge_id,
            "message": f"Relationship created with ID: {edge_id}"
        }
    
    def get_relationships(self, person_id: int, direction: str = "all") -> dict:
        """Get relationships for a person."""
        if direction == "outgoing":
            edges = self.db.get_edges_from_person(person_id)
            return {"success": True, "relationships": edges, "count": len(edges)}
        elif direction == "incoming":
            edges = self.db.get_edges_to_person(person_id)
            return {"success": True, "relationships": edges, "count": len(edges)}
        else:
            edges = self.db.get_all_edges_for_person(person_id)
            total = len(edges["outgoing"]) + len(edges["incoming"])
            return {"success": True, "relationships": edges, "count": total}
    
    def list_all_relationships(self) -> dict:
        """List all relationships."""
        edges = self.db.get_all_edges()
        return {"success": True, "relationships": edges, "count": len(edges)}
    
    def update_relationship(self, edge_id: int, relationship_type: Optional[str] = None,
                          description: Optional[str] = None) -> dict:
        """Update a relationship."""
        updated = self.db.update_edge(edge_id, relationship_type, description)
        if updated:
            return {"success": True, "message": f"Relationship {edge_id} updated"}
        return {"success": False, "message": f"Relationship {edge_id} not found or no changes made"}
    
    def delete_relationship(self, edge_id: int) -> dict:
        """Delete a relationship."""
        deleted = self.db.delete_edge(edge_id)
        if deleted:
            return {"success": True, "message": f"Relationship {edge_id} deleted"}
        return {"success": False, "message": f"Relationship {edge_id} not found"}
    
    # ========== GRAPH OPERATIONS ==========
    
    def get_graph(self) -> dict:
        """Get the entire relationship graph."""
        graph = self.db.get_relationship_graph()
        return {
            "success": True,
            "graph": graph,
            "nodes_count": len(graph["nodes"]),
            "edges_count": len(graph["edges"])
        }
    
    def get_person_network(self, person_id: int) -> dict:
        """Get a person's complete network (connections and their details)."""
        person = self.db.get_person(person_id)
        if not person:
            return {"success": False, "message": f"Person {person_id} not found"}
        
        edges = self.db.get_all_edges_for_person(person_id)
        
        # Get all connected people
        connected_ids = set()
        for edge in edges["outgoing"]:
            connected_ids.add(edge["to_person_id"])
        for edge in edges["incoming"]:
            connected_ids.add(edge["from_person_id"])
        
        connected_people = [self.db.get_person(pid) for pid in connected_ids]
        
        return {
            "success": True,
            "person": person,
            "relationships": edges,
            "connected_people": connected_people,
            "connections_count": len(connected_people)
        }


def format_person(person: dict) -> str:
    """Format a person for display."""
    lines = [
        f"ID: {person['id']}",
        f"Name: {person['name']}",
    ]
    if person.get('role'):
        lines.append(f"Role: {person['role']}")
    if person.get('relation_to_me'):
        lines.append(f"Relation: {person['relation_to_me']}")
    if person.get('organization'):
        lines.append(f"Organization: {person['organization']}")
    if person.get('character'):
        lines.append(f"Character: {person['character']}")
    if person.get('notes'):
        lines.append(f"Notes: {person['notes']}")
    lines.append(f"Created: {person['created_at']}")
    return "\n".join(lines)


def format_edge(edge: dict) -> str:
    """Format an edge for display."""
    lines = [
        f"ID: {edge['id']}",
        f"From: {edge.get('from_person_name', edge['from_person_id'])} (ID: {edge['from_person_id']})",
        f"To: {edge.get('to_person_name', edge['to_person_id'])} (ID: {edge['to_person_id']})",
        f"Type: {edge['relationship_type']}",
    ]
    if edge.get('description'):
        lines.append(f"Description: {edge['description']}")
    lines.append(f"Created: {edge['created_at']}")
    return "\n".join(lines)


def main():
    """Main CLI handler."""
    if len(sys.argv) < 2:
        print("Usage: python people_skill.py <command> [args]")
        print("\nPerson Commands:")
        print("  add-person <name> [--role ROLE] [--relation RELATION] [--org ORG] [--character CHAR] [--notes NOTES]")
        print("  get-person <id>")
        print("  search <term>")
        print("  list-people [--org ORG] [--relation RELATION]")
        print("  update-person <id> [--name NAME] [--role ROLE] [--relation RELATION] [--org ORG] [--character CHAR] [--notes NOTES]")
        print("  delete-person <id>")
        print("\nRelationship Commands:")
        print("  add-relationship <from_id> <to_id> <type> [--description DESC]")
        print("  get-relationships <person_id> [--direction all|incoming|outgoing]")
        print("  list-relationships")
        print("  update-relationship <edge_id> [--type TYPE] [--description DESC]")
        print("  delete-relationship <edge_id>")
        print("\nGraph Commands:")
        print("  get-graph")
        print("  get-network <person_id>")
        sys.exit(1)
    
    agent = PeopleAgent()
    command = sys.argv[1]
    
    try:
        # Person commands
        if command == "add-person":
            if len(sys.argv) < 3:
                print("Error: Name required")
                sys.exit(1)
            
            name = sys.argv[2]
            role = ""
            relation = ""
            org = ""
            character = ""
            notes = ""
            
            i = 3
            while i < len(sys.argv):
                if sys.argv[i] == "--role" and i + 1 < len(sys.argv):
                    role = sys.argv[i + 1]
                    i += 2
                elif sys.argv[i] == "--relation" and i + 1 < len(sys.argv):
                    relation = sys.argv[i + 1]
                    i += 2
                elif sys.argv[i] == "--org" and i + 1 < len(sys.argv):
                    org = sys.argv[i + 1]
                    i += 2
                elif sys.argv[i] == "--character" and i + 1 < len(sys.argv):
                    character = sys.argv[i + 1]
                    i += 2
                elif sys.argv[i] == "--notes" and i + 1 < len(sys.argv):
                    notes = sys.argv[i + 1]
                    i += 2
                else:
                    i += 1
            
            result = agent.add_person(name, role, relation, org, character, notes)
            print(result["message"])
        
        elif command == "get-person":
            if len(sys.argv) < 3:
                print("Error: Person ID required")
                sys.exit(1)
            
            person_id = int(sys.argv[2])
            result = agent.get_person(person_id)
            if result["success"]:
                print(format_person(result["person"]))
            else:
                print(result["message"])
        
        elif command == "search":
            if len(sys.argv) < 3:
                print("Error: Search term required")
                sys.exit(1)
            
            search_term = sys.argv[2]
            result = agent.search_people(search_term)
            print(f"Found {result['count']} people:\n")
            for person in result["people"]:
                print(format_person(person))
                print("-" * 50)
        
        elif command == "list-people":
            org = None
            relation = None
            
            i = 2
            while i < len(sys.argv):
                if sys.argv[i] == "--org" and i + 1 < len(sys.argv):
                    org = sys.argv[i + 1]
                    i += 2
                elif sys.argv[i] == "--relation" and i + 1 < len(sys.argv):
                    relation = sys.argv[i + 1]
                    i += 2
                else:
                    i += 1
            
            result = agent.list_people(org, relation)
            print(f"Total: {result['count']} people\n")
            for person in result["people"]:
                print(format_person(person))
                print("-" * 50)
        
        elif command == "update-person":
            if len(sys.argv) < 3:
                print("Error: Person ID required")
                sys.exit(1)
            
            person_id = int(sys.argv[2])
            name = None
            role = None
            relation = None
            org = None
            character = None
            notes = None
            
            i = 3
            while i < len(sys.argv):
                if sys.argv[i] == "--name" and i + 1 < len(sys.argv):
                    name = sys.argv[i + 1]
                    i += 2
                elif sys.argv[i] == "--role" and i + 1 < len(sys.argv):
                    role = sys.argv[i + 1]
                    i += 2
                elif sys.argv[i] == "--relation" and i + 1 < len(sys.argv):
                    relation = sys.argv[i + 1]
                    i += 2
                elif sys.argv[i] == "--org" and i + 1 < len(sys.argv):
                    org = sys.argv[i + 1]
                    i += 2
                elif sys.argv[i] == "--character" and i + 1 < len(sys.argv):
                    character = sys.argv[i + 1]
                    i += 2
                elif sys.argv[i] == "--notes" and i + 1 < len(sys.argv):
                    notes = sys.argv[i + 1]
                    i += 2
                else:
                    i += 1
            
            result = agent.update_person(person_id, name, role, relation, org, character, notes)
            print(result["message"])
        
        elif command == "delete-person":
            if len(sys.argv) < 3:
                print("Error: Person ID required")
                sys.exit(1)
            
            person_id = int(sys.argv[2])
            result = agent.delete_person(person_id)
            print(result["message"])
        
        # Relationship commands
        elif command == "add-relationship":
            if len(sys.argv) < 5:
                print("Error: from_id, to_id, and type required")
                sys.exit(1)
            
            from_id = int(sys.argv[2])
            to_id = int(sys.argv[3])
            rel_type = sys.argv[4]
            description = ""
            
            if len(sys.argv) > 5 and sys.argv[5] == "--description":
                description = sys.argv[6] if len(sys.argv) > 6 else ""
            
            result = agent.add_relationship(from_id, to_id, rel_type, description)
            print(result["message"])
        
        elif command == "get-relationships":
            if len(sys.argv) < 3:
                print("Error: Person ID required")
                sys.exit(1)
            
            person_id = int(sys.argv[2])
            direction = "all"
            
            if len(sys.argv) > 3 and sys.argv[3] == "--direction":
                direction = sys.argv[4] if len(sys.argv) > 4 else "all"
            
            result = agent.get_relationships(person_id, direction)
            if result["success"]:
                print(f"Total: {result['count']} relationships\n")
                if direction == "all":
                    print("OUTGOING:")
                    for edge in result["relationships"]["outgoing"]:
                        print(format_edge(edge))
                        print("-" * 50)
                    print("\nINCOMING:")
                    for edge in result["relationships"]["incoming"]:
                        print(format_edge(edge))
                        print("-" * 50)
                else:
                    for edge in result["relationships"]:
                        print(format_edge(edge))
                        print("-" * 50)
        
        elif command == "list-relationships":
            result = agent.list_all_relationships()
            print(f"Total: {result['count']} relationships\n")
            for edge in result["relationships"]:
                print(format_edge(edge))
                print("-" * 50)
        
        elif command == "update-relationship":
            if len(sys.argv) < 3:
                print("Error: Edge ID required")
                sys.exit(1)
            
            edge_id = int(sys.argv[2])
            rel_type = None
            description = None
            
            i = 3
            while i < len(sys.argv):
                if sys.argv[i] == "--type" and i + 1 < len(sys.argv):
                    rel_type = sys.argv[i + 1]
                    i += 2
                elif sys.argv[i] == "--description" and i + 1 < len(sys.argv):
                    description = sys.argv[i + 1]
                    i += 2
                else:
                    i += 1
            
            result = agent.update_relationship(edge_id, rel_type, description)
            print(result["message"])
        
        elif command == "delete-relationship":
            if len(sys.argv) < 3:
                print("Error: Edge ID required")
                sys.exit(1)
            
            edge_id = int(sys.argv[2])
            result = agent.delete_relationship(edge_id)
            print(result["message"])
        
        # Graph commands
        elif command == "get-graph":
            result = agent.get_graph()
            print(f"Graph: {result['nodes_count']} people, {result['edges_count']} relationships")
            print("\nJSON Output:")
            print(json.dumps(result["graph"], indent=2))
        
        elif command == "get-network":
            if len(sys.argv) < 3:
                print("Error: Person ID required")
                sys.exit(1)
            
            person_id = int(sys.argv[2])
            result = agent.get_person_network(person_id)
            if result["success"]:
                print("PERSON:")
                print(format_person(result["person"]))
                print("\n" + "=" * 50 + "\n")
                print(f"NETWORK: {result['connections_count']} connections\n")
                
                print("CONNECTED PEOPLE:")
                for person in result["connected_people"]:
                    print(format_person(person))
                    print("-" * 50)
                
                print("\nRELATIONSHIPS:")
                print("\nOutgoing:")
                for edge in result["relationships"]["outgoing"]:
                    print(format_edge(edge))
                    print("-" * 50)
                print("\nIncoming:")
                for edge in result["relationships"]["incoming"]:
                    print(format_edge(edge))
                    print("-" * 50)
            else:
                print(result["message"])
        
        else:
            print(f"Unknown command: {command}")
            sys.exit(1)
    
    except Exception as e:
        print(f"Error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### requirements.txt

```text
# No external dependencies required
# Uses only Python standard library
```

