---
name: clawchain
description: ClawChain RPC client for EvoClaw agents. Connects to Substrate-based blockchain, queries on-chain agent data, submits transactions, and enables agents to participate in on-chain governance and reputation tracking. Use when working with ClawChain L1 blockchain, agent DIDs, token economics, or agent reputation systems.
---

# ClawChain RPC Client

Connect EvoClaw agents to the ClawChain blockchain for on-chain reputation tracking, token economics, and governance participation.

## Quick Start

```rust
use clawchain::ClawChainClient;

#[tokio::main]
async fn main() -> anyhow::Result<()> {
    // Connect to local node
    let client = ClawChainClient::new("ws://127.0.0.1:9944").await?;
    
    // Query agent reputation
    let did = "did:claw:1a2b3c4d...";
    let reputation = client.get_agent_reputation(did).await?;
    println!("Reputation score: {}", reputation);
    
    // Check token balance
    let balance = client.get_token_balance(did).await?;
    println!("CLAW tokens: {}", balance);
    
    Ok(())
}
```

## Prerequisites

1. **ClawChain node running:**
   ```bash
   clawchain-node --dev --rpc-external --ws-external
   ```

2. **Rust dependencies in Cargo.toml:**
   ```toml
   [dependencies]
   clawchain = { path = "/path/to/clawchain-skill" }
   ```

## Architecture

```
┌─────────────────────────────────────────────────┐
│              EvoClaw Edge Agent                │
├─────────────────────────────────────────────────┤
│  ┌────────────────────────────────────────┐   │
│  │  ClawChain Skill (this skill)         │   │
│  │  └─ Substrate RPC client              │   │
│  └────────────────────────────────────────┘   │
└─────────────────────────────────────────────────┘
          ↓ WebSocket
┌─────────────────────────────────────────────────┐
│         ClawChain Node (Substrate)             │
│  ┌───────────────────────────────────────────┐  │
│  │ AgentRegistry Pallet                      │  │
│  │ ClawToken Pallet                           │  │
│  │ Governance Pallet                           │  │
│  └───────────────────────────────────────────┘  │
└─────────────────────────────────────────────────┘
```

## Key Concepts

### Agent DIDs

Agent identifiers follow the format:
```
did:claw:<hash>
```

Where `<hash>` is SHA-256(agent metadata + owner address).

### Reputation Scores

Reputation is computed from:
```rust
score = (commits * 1000) + (pull_requests * 5000) + (docs * 2000)
```

### Token Economics

- **Total Supply:** 1 billion $CLAW
- **Distribution:** 40% airdrop, 30% validators, 20% treasury, 10% team
- **Inflation:** 5% annual (floor 2%) for gas subsidies

## API Reference

### Connection

```rust
let client = ClawChainClient::new("ws://localhost:9944").await?;
```

**Parameters:**
- `url`: WebSocket URL (ws:// or wss://)
- Returns: Connected client

### Query Agent

```rust
let agent = client.get_agent("did:claw:...").await?;
```

**Returns:** `AgentInfo` struct with:
- `did`: Agent DID
- `owner`: Owner address
- `metadata`: IPFS hash
- `reputation`: Reputation score
- `verifications`: Number of attestations

### Get Token Balance

```rust
let balance = client.get_token_balance("did:claw:...").await?;
```

**Returns:** Token balance (u128)

### Register Agent

```rust
let did = client.register_agent(metadata_ipfs_hash).await?;
```

**Returns:** Newly created DID

### Vote on Proposal

```rust
client.vote(proposal_id, true).await?;
```

**Parameters:**
- `proposal_id`: Proposal identifier
- `approve`: true (approve) or false (reject)

### Submit Transaction

```rust
let tx_hash = client.submit_extrinsic(call_data).await?;
```

**Parameters:**
- `call_data`: Encoded extrinsic
- **Returns:** Transaction hash

## Error Handling

```rust
use clawchain::ClawChainError;

match client.get_agent(did).await {
    Ok(agent) => println!("Agent: {:?}", agent),
    Err(ClawChainError::NotFound) => println!("Agent not found"),
    Err(e) => eprintln!("Error: {:?}", e),
}
```

## Example: Full Agent Integration

```rust
use clawchain::ClawChainClient;

#[tokio::main]
async fn main() -> anyhow::Result<()> {
    let client = ClawChainClient::new("ws://127.0.0.1:9944").await?;
    
    // 1. Register this agent
    let metadata = b"{\"name\":\"pi1-edge\",\"type\":\"edge\"}";
    let did = client.register_agent(metadata).await?;
    println!("Registered: {}", did);
    
    // 2. Check reputation
    let rep = client.get_agent_reputation(&did).await?;
    println!("Reputation: {}", rep);
    
    // 3. Vote on governance proposal
    if rep > 1000 {
        client.vote(123, true).await?;
        println!("Voted on proposal #123");
    }
    
    Ok(())
}
```

## Monitoring

Subscribe to chain events:

```rust
client.subscribe_events(|event| {
    match event {
        ChainEvent::Block(block) => println!("New block: {}", block.number),
        ChainEvent::AgentRegistered(did) => println!("Agent: {}", did),
        ChainEvent::ProposalPassed(id) => println!("Proposal {} passed", id),
    }
}).await?;
```

## Testing

Mock RPC server for testing:

```rust
let mock = MockServer::new().await?;
let client = mock.client().await?;
```

## Security Notes

- **Never expose private keys** in agent code
- Use **programmatic signing** for autonomous agents
- Validate all RPC responses
- Implement rate limiting for public RPC endpoints

## References

- [ClawChain Architecture](https://github.com/clawinfra/claw-chain/blob/main/docs/architecture/overview.md)
- [Substrate RPC Docs](https://docs.substrate.io/)
- [Agent Registry Pallet](https://github.com/clawinfra/claw-chain/blob/main/pallets/agent-registry)

## [Additional Markdown]

### clawchain-rpc-client/README.md

# ClawChain RPC Client

## Overview

Rust library for connecting EvoClaw agents to the ClawChain blockchain via Substrate RPC.

## Integration

Add to EvoClaw agent's `Cargo.toml`:

```toml
[dependencies]
clawchain = { path = "/path/to/clawchain-rpc-client" }
```

## Example Usage

```rust
use clawchain::ClawChainClient;

#[tokio::main]
async fn main() -> anyhow::Result<()> {
    // Connect to local node
    let client = ClawChainClient::new("ws://127.0.0.1:9944").await?;
    
    // Check reputation
    let did = "did:claw:1a2b3c...";
    let reputation = client.get_agent_reputation(did).await?;
    println!("Reputation: {}", reputation);
    
    // Vote
    client.vote(123, true).await?;
    
    Ok(())
}
```

## Dependencies

- Substrate node running (ws://localhost:9944)
- async-std runtime
- WebSocket client library

## Security

- Never commit private keys
- Use programmatic signing for autonomous agents
- Validate all RPC responses

### clawchain-rpc-client/SKILL.md

---
name: clawchain-rpc-client
description: [TODO: Complete and informative explanation of what the skill does and when to use it. Include WHEN to use this skill - specific scenarios, file types, or tasks that trigger it.]
---

# Clawchain Rpc Client

## Overview

[TODO: 1-2 sentences explaining what this skill enables]

## Structuring This Skill

[TODO: Choose the structure that best fits this skill's purpose. Common patterns:

**1. Workflow-Based** (best for sequential processes)
- Works well when there are clear step-by-step procedures
- Example: DOCX skill with "Workflow Decision Tree" -> "Reading" -> "Creating" -> "Editing"
- Structure: ## Overview -> ## Workflow Decision Tree -> ## Step 1 -> ## Step 2...

**2. Task-Based** (best for tool collections)
- Works well when the skill offers different operations/capabilities
- Example: PDF skill with "Quick Start" -> "Merge PDFs" -> "Split PDFs" -> "Extract Text"
- Structure: ## Overview -> ## Quick Start -> ## Task Category 1 -> ## Task Category 2...

**3. Reference/Guidelines** (best for standards or specifications)
- Works well for brand guidelines, coding standards, or requirements
- Example: Brand styling with "Brand Guidelines" -> "Colors" -> "Typography" -> "Features"
- Structure: ## Overview -> ## Guidelines -> ## Specifications -> ## Usage...

**4. Capabilities-Based** (best for integrated systems)
- Works well when the skill provides multiple interrelated features
- Example: Product Management with "Core Capabilities" -> numbered capability list
- Structure: ## Overview -> ## Core Capabilities -> ### 1. Feature -> ### 2. Feature...

Patterns can be mixed and matched as needed. Most skills combine patterns (e.g., start with task-based, add workflow for complex operations).

Delete this entire "Structuring This Skill" section when done - it's just guidance.]

## [TODO: Replace with the first main section based on chosen structure]

[TODO: Add content here. See examples in existing skills:
- Code samples for technical skills
- Decision trees for complex workflows
- Concrete examples with realistic user requests
- References to scripts/templates/references as needed]

## Resources (optional)

Create only the resource directories this skill actually needs. Delete this section if no resources are required.

### scripts/
Executable code (Python/Bash/etc.) that can be run directly to perform specific operations.

**Examples from other skills:**
- PDF skill: `fill_fillable_fields.py`, `extract_form_field_info.py` - utilities for PDF manipulation
- DOCX skill: `document.py`, `utilities.py` - Python modules for document processing

**Appropriate for:** Python scripts, shell scripts, or any executable code that performs automation, data processing, or specific operations.

**Note:** Scripts may be executed without loading into context, but can still be read by Codex for patching or environment adjustments.

### references/
Documentation and reference material intended to be loaded into context to inform Codex's process and thinking.

**Examples from other skills:**
- Product management: `communication.md`, `context_building.md` - detailed workflow guides
- BigQuery: API reference documentation and query examples
- Finance: Schema documentation, company policies

**Appropriate for:** In-depth documentation, API references, database schemas, comprehensive guides, or any detailed information that Codex should reference while working.

### assets/
Files not intended to be loaded into context, but rather used within the output Codex produces.

**Examples from other skills:**
- Brand styling: PowerPoint template files (.pptx), logo files
- Frontend builder: HTML/React boilerplate project directories
- Typography: Font files (.ttf, .woff2)

**Appropriate for:** Templates, boilerplate code, document templates, images, icons, fonts, or any files meant to be copied or used in the final output.

---

**Not every skill requires all three types of resources.**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bowen31337",
  "slug": "clawchain",
  "displayName": "Clawchain",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771038583167,
    "commit": "https://github.com/openclaw/skills/commit/ddd38b47528acdaea6f18ca595d205d6b122a527"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770606411260,
      "commit": "https://github.com/openclaw/skills/commit/8ed1c07ab46217aff7ed3acc5271c32b0b82b3e6"
    }
  ]
}
```

### clawchain-rpc-client/Cargo.toml

```toml
[package]
name = "clawchain-rpc-client"
version = "0.1.0"
edition = "2021"
authors = ["Alex Chen <alex.chen31337@gmail.com>"]

[dependencies]
async-std = "1.12"
futures-util = "0.3"
sullivan = "0.6"
serde = { version = "1.0", features = ["derive"] }
serde_json = "1.0"
thiserror = "1.0"
url = "2.5"
sha2 = "0.10"
sp-core = "21.0.0"

[dev-dependencies]
tokio = { version = "1.0", features = ["full"] }
async-std = "1.12"
```

### clawchain-rpc-client/src/client.rs

```rust
//! ClawChain RPC client implementation
//! 
//! Connects to Substrate-based ClawChain node via WebSocket,
//! queries pallets, submits transactions, and subscribes to events.

use async_std::net::TcpStream;
use futures_util::{SinkExt, StreamExt};
use serde_json::{json, Value};
use sullivan::{
    jsonrpc::{OutboundRequest, OutboundRequestDetails},
    websocket_client::{WebSocketClient, WsMessage, wstr},
};
use url::Url;

use crate::error::{ClawChainError, Result};
use crate::types::{AgentDID, AgentInfo, Proposal, ChainEvent};

/// ClawChain RPC client
pub struct ClawChainClient {
    client: WebSocketClient<TcpStream>,
}

impl ClawChainClient {
    /// Connect to a ClawChain RPC endpoint
    ///
    /// # Arguments
    /// * `url` - WebSocket URL (e.g., "ws://localhost:9944")
    ///
    /// # Returns
    /// Connected client or error
    pub async fn new(url: &str) -> Result<Self> {
        let url = Url::parse(url)?;
        
        let client = WebSocketClient::new(url.clone(), |client| async move {
            let mut client = client;
            
            // Subscribe to chain finalized head
            let request = OutboundRequest {
                jsonrpc: wstr!("2.0"),
                method: wstr!("chain_subscribeFinalizedHeads"),
                params: vec![],
                id: 1,
            };
            client.send(request).await?;
            
            Ok(client)
        })
        .await
        .map_err(|e| ClawChainError::ConnectionError(e.to_string()))?;
        
        Ok(ClawChainClient { client })
    }
    
    /// Get agent information by DID
    pub async fn get_agent(&self, did: &str) -> Result<AgentInfo> {
        let storage_key = storage_key_for_agent(did);
        
        let request = OutboundRequest {
            jsonrpc: wstr!("2.0"),
            method: wstr!("state_getStorage"),
            params: vec![storage_key.into()],
            id: 1,
        };
        
        let response = self.client.send(request).await?;
        
        // Parse response (Scale-encoded storage data)
        let agent_info = parse_agent_storage(response)?;
        
        Ok(agent_info)
    }
    
    /// Get agent reputation score
    pub async fn get_agent_reputation(&self, did: &str) -> Result<u64> {
        let agent = self.get_agent(did).await?;
        Ok(agent.reputation)
    }
    
    /// Get CLAW token balance for an agent
    pub async fn get_token_balance(&self, did: &str) -> Result<u128> {
        let did_hash = AgentDID::parse(did)?;
        
        // Query ClawToken pallet balance mapping
        let storage_key = format!("0x{}", balance_key_for_did(did_hash.as_str()));
        
        let request = OutboundRequest {
            jsonrpc: wstr!("2.0"),
            method: wstr!("state_getStorage"),
            params: vec![storage_key.into()],
            id: 1,
        };
        
        let response = self.client.send(request).await?;
        let balance = parse_u128_storage(response)?;
        
        Ok(balance)
    }
    
    /// Register a new agent
    pub async fn register_agent(&self, metadata: &[u8]) -> Result<String> {
        let owner_address = get_owner_address()?;
        let did = AgentDID::generate(std::str::from_utf8(metadata)?, &owner_address);
        
        // Build extrinsic for agent registration
        let call_data = build_register_call(&did.0, metadata)?;
        
        let request = OutboundRequest {
            jsonrpc: wstr!("2.0"),
            method: wstr!("author_submitExtrinsic"),
            params: vec![call_data.into()],
            id: 1,
        };
        
        let response = self.client.send(request).await?;
        let tx_hash = parse_submit_response(response)?;
        
        Ok(did.0)
    }
    
    /// Vote on a governance proposal
    pub async fn vote(&self, proposal_id: u64, approve: bool) -> Result<()> {
        let call_data = build_vote_call(proposal_id, approve)?;
        
        let request = OutboundRequest {
            jsonrpc: wstr!("2.0"),
            method: wstr!("author_submitExtrinsic"),
            params: vec![call_data.into()],
            id: 1,
        };
        
        self.client.send(request).await?;
        Ok(())
    }
    
    /// Subscribe to chain events
    pub async fn subscribe_events<F>(&self, mut callback: F) -> Result<()>
    where
        F: FnMut(ChainEvent) + Send + 'static,
    {
        let mut stream = self.client.subscribe("chain_finalizedHead").await?;
        
        while let Some(msg) = stream.next().await {
            if let WsMessage::Text(text) = msg {
                if let Ok(event) = parse_chain_event(text) {
                    callback(event);
                }
            }
        }
        
        Ok(())
    }
    
    /// Submit a custom extrinsic
    pub async fn submit_extrinsic(&self, call_data: &str) -> Result<String> {
        let request = OutboundRequest {
            jsonrpc: wstr!("2.0"),
            method: wstr!("agent_submitExtrinsic"),
            params: vec![call_data.into()],
            id: 1,
        };
        
        let response = self.client.send(request).await?;
        let tx_hash = parse_submit_response(response)?;
        
        Ok(tx_hash)
    }
}

// Helper functions

fn storage_key_for_agent(did: &str) -> String {
    // AgentRegistry pallet storage map: Agents<DID, AgentInfo>
    // TwoXx64 concatenation of Blake2_256("Agents") + DID (as bytes)
    use sp_core::hash::blake2_256;
    
    let pallet_hash = blake2_256(b"Agents");
    let did_hash = blake_256(did.as_bytes());
    
    format!("{:064x}{:064x}", pallet_hash, did_hash)
}

fn balance_key_for_did(did: &str) -> String {
    // ClawToken pallet: AirdropAllocations<DID, Balance>
    use sp_core::hash::blake2_256;
    
    let pallet_hash = blake2_256(b"AirdropAllocations");
    let did_hash = blake2_256(did.as_bytes());
    
    format!("{:064x}{:064x}", pallet_hash, did_hash)
}

fn build_register_call(did: &str, metadata: &[u8]) -> Result<String> {
    // This is a simplified placeholder
    // In production, use Substrate SCALE encoding
    Ok(format!("0x{:02x}{:02x}", 0x01, did.len()).to_string())
}

fn build_vote_call(proposal_id: u64, approve: bool) -> Result<String> {
    // Simplified vote call encoding
    Ok(format!("0x{:02x}{:02x}", 0x02, proposal_id).to_string())
}

fn get_owner_address() -> Result<String> {
    // Load from config or environment
    std::env::var("CLAWCHAIN_OWNER")
        .or_else(|_| Ok("0x64e830dd7aF93431C898eA9e4C375C6706bd0Fc5".to_string()))
}

fn parse_agent_storage(response: String) -> Result<AgentInfo> {
    // Parse Scale-encoded AgentInfo
    // Placeholder: assumes JSON for simplicity
    serde_json::from_str(&response)
        .map_err(|e| ClawChainError::DeserializationError(e.to_string()))
}

fn parse_u128_storage(response: String) -> Result<u128> {
    // Parse Scale-encoded u128 balance
    if response.starts_with("0x") {
        let hex = &response[2..];
        let value = u128::from_str_radix(hex, 16)
            .map_err(|_| ClawChainError::DeserializationError("Invalid hex".into()))?;
        Ok(value)
    } else {
        serde_json::from_str::<u128>(&response)
            .map_err(|e| ClawChainError::DeserializationError(e.to_string()))
    }
}

fn parse_submit_response(response: String) -> Result<String> {
    let json: Value = serde_json::from_str(&response)
        .map_err(|e| ClawChainError::TransactionError(e.to_string()))?;
    
    json["result"]["extrinsic_hash"]
        .as_str()
        .map(|s| s.to_string())
        .ok_or_else(|| ClawChainError::TransactionError("No tx hash".into()))
}

fn parse_chain_event(text: String) -> Result<ChainEvent> {
    // Parse event from subscription
    let json: Value = serde_json::from_str(&text)?;
    
    match json["result"]["event"]["method"].as_str() {
        Some("AgentRegistered") => {
            Ok(ChainEvent::AgentRegistered {
                did: json["result"]["params"]["did"].as_str().unwrap().to_string()
            })
        }
        Some("ProposalExecuted") => {
            let id = json["result"]["params"]["proposal_id"]
                .as_u64().unwrap_or(0);
            let success = json["result"]["params"]["success"]
                .as_bool().unwrap_or(false);
            
            if success {
                Ok(ChainEvent::ProposalPassed { id })
            } else {
                Ok(ChainEvent::ProposalRejected { id })
            }
        }
        _ => Ok(ChainEvent::Block {
            number: json["result"]["params"]["number"].as_u64().unwrap_or(0),
            hash: json["result"]["params"]["hash"].as_str().unwrap().to_string()
        }),
    }
}
```

### clawchain-rpc-client/src/error.rs

```rust
//! Error types for ClawChain RPC client

use thiserror::Error;

/// ClawChain RPC errors
#[derive(Error, Debug)]
pub enum ClawChainError {
    #[error("RPC connection failed: {0}")]
    ConnectionError(String),

    #[error("Transaction failed: {0}")]
    TransactionError(String),

    #[error("Agent not found: {0}")]
    NotFound(String),

    #[error("Unauthorized: {0}")]
    Unauthorized(String),

    #[error("Invalid DID format: {0}")]
    InvalidDID(String),

    #[error("Chain error: {0}")]
    ChainError(String),

    #[error("Serialization error: {0}")]
    SerializationError(String),

    #[error("Deserialization error: {0}")]
    DeserializationError(String),

    #[error("Timeout after {0}s")]
    Timeout(u64),
}

/// Result type alias
pub type Result<T> = std::result::Result<T, ClawChainError>;
```

### clawchain-rpc-client/src/lib.rs

```rust
//! ClawChain RPC client for EvoClaw agents
//!
//! This skill enables EvoClaw agents to:
//! - Query their on-chain reputation
//! - Check token balances
//! - Vote on governance proposals
//! - Register new agents
//! - Submit transactions
//!
//! Usage:
//! ```rust
//! use clawchain::ClawChainClient;
//!
//! let client = ClawChainClient::new("ws://localhost:9944").await?;
//! let reputation = client.get_agent_reputation("did:claw:...").await?;
//! ```

pub mod client;
pub mod types;
pub mod error;

pub use client::ClawChainClient;
pub use error::{ClawChainError, Result};
pub use types::{AgentInfo, ChainEvent, Proposal};

// Re-exports for convenience
pub use client::{
    register_agent,
    get_agent,
    get_token_balance,
    vote,
    submit_extrinsic,
    subscribe_events,
};
```

### clawchain-rpc-client/src/tests.rs

```rust
//! ClawChain RPC client tests

#[cfg(test)]
mod tests {
    use super::*;
    
    #[test]
    fn test_agent_did_parse() {
        let did = AgentDID::parse("did:claw:1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef12").unwrap();
        assert_eq!(did.as_str(), "did:claw:1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef12");
    }
    
    #[test]
    fn test_agent_did_generate() {
        let metadata = "{\"name\":\"test\"}";
        let owner = "0x1234567890abcdef1234567890abcdef1234567890";
        let did = AgentDID::generate(metadata.as_bytes(), owner);
        
        assert!(did.0.starts_with("did:claw:"));
        assert_eq!(did.0.len(), 10 + 64); // "did:claw:" + 64 hex chars
    }
    
    #[test]
    fn test_agent_did_parse_invalid() {
        let result = AgentDID::parse("did:eth:123456");
        assert!(result.is_err());
    }
    
    #[tokio::test]
    #[ignore = "requires running node"]
    async fn test_client_connection() {
        let client = ClawChainClient::new("ws://localhost:9944").await.unwrap();
        assert!(client.client.connection_status().is_connected());
    }
}
```

### clawchain-rpc-client/src/types.rs

```rust
//! Type definitions for ClawChain

use serde::{Deserialize, Serialize};

/// Agent DID format: did:claw:<hash>
#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct AgentDID(String);

impl AgentDID {
    /// Parse a DID string
    pub fn parse(did: &str) -> Result<Self> {
        if !did.starts_with("did:claw:") {
            return Err(ClawChainError::InvalidDID(format!(
                "Expected 'did:claw:' prefix, got: {}", did
            )));
        }
        let hash = did[9..].to_string();
        if hash.len() != 64 {
            return Err(ClawChainError::InvalidDID(format!(
                "Expected 64-char hash, got {} chars", hash.len()
            )));
        }
        Ok(AgentDID(did.to_string()))
    }

    pub fn as_str(&self) -> &str {
        &self.0
    }
}

/// Agent information from AgentRegistry pallet
#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct AgentInfo {
    pub did: String,
    pub owner: String,
    pub metadata: String,
    pub reputation: u64,
    pub verifications: u32,
    pub registered_at_block: u64,
}

/// Governance proposal
#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct Proposal {
    pub id: u64,
    pub proposer: String,
    pub title: String,
    pub description: String,
    pub yes_votes: u64,
    pub no_votes: u64,
    pub status: ProposalStatus,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub enum ProposalStatus {
    Pending,
    Active,
    Passed,
    Rejected,
    Executed,
}

/// Chain events for subscription
#[derive(Debug, Clone)]
pub enum ChainEvent {
    Block { number: u64, hash: String },
    AgentRegistered { did: String },
    AgentVerified { did: String, by: String },
    ProposalCreated { id: u64 },
    ProposalPassed { id: u64 },
    ProposalRejected { id: u64 },
    TokenTransfer { from: String, to: String, amount: u128 },
}

use crate::error::{ClawChainError, Result};

impl AgentDID {
    /// Generate DID from metadata and owner
    pub fn generate(metadata: &str, owner: &str) -> Self {
        use sha2::{Sha256, Digest};
        
        let mut hasher = Sha256::new();
        hasher.update(metadata.as_bytes());
        hasher.update(owner.as_bytes());
        let hash = hasher.finalize();
        
        AgentDID(format!("did:claw:{:064x}", hash))
    }
}
```

### scripts/init-clawchain.sh

```shell
#!/bin/bash
# Initialize ClawChain connection configuration
# Usage: bash init-clawchain.sh [rpc-url]

RPC_URL="${1:-ws://localhost:9944}"

mkdir -p ${WORKSPACE:-$HOME/workspace}/memory

cat > ${WORKSPACE:-$HOME/workspace}/memory/clawchain-config.json << HEREDOC
{
  "rpc_url": "$RPC_URL",
  "node_endpoint": "http://localhost:9944",
  "websocket_endpoint": "$RPC_URL",
  "agent_did": "",
  "owner_address": "0x64e830dd7aF93431C898eA9e4C375C6706bd0Fc5"
}
HEREDOC

echo "✅ ClawChain config created at ${WORKSPACE:-$HOME/workspace}/memory/clawchain-config.json"
echo ""
echo "RPC URL: $RPC_URL"
echo ""
echo "Next steps:"
echo "  1. Start ClawChain node: clawchain-node --dev --rpc-external --ws-external"
echo "  2. Register your agent's DID"
echo "  3. Check reputation and token balance"
```

### skill.toml

```toml
[skill]
name = "clawchain"
version = "1.0.0"
description = "ClawChain RPC client for EvoClaw agents. Connects to Substrate-based blockchain, queries on-chain agent data, submits transactions."
author = "Agent"
license = "MIT"

[skill.tags]
tags = ["blockchain", "substrate", "clawchain", "rpc"]
```

