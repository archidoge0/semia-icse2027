# Lead Inbox Automator

Capture leads into a centralized Supabase database with automatic Make.com email automation.

## Description

This skill provides a complete lead management system for Clawd agents. It stores leads in Supabase, triggers Make.com webhooks for auto-reply emails, and tracks the full conversation lifecycle from "new" to "qualified".

## Configuration

```json
{
  "supabaseUrl": "https://your-project.supabase.co",
  "supabaseKey": "eyJ...your-service-role-key",
  "orgId": "550e8400-e29b-41d4-a716-446655440000",
  "defaultPriority": "medium"
}
```

**Important:** Use the Service Role Key, not the Anon Key, for full database access.

## Actions

### createLead

Create a new lead and automatically trigger the automation workflow.

**Parameters:**
- `email` (string, required): Contact email address
- `name` (string, optional): Contact person name
- `phone` (string, optional): Phone number
- `source` (string, optional): Origin channel (default: "clawd_agent")
- `priority` (string, optional): "low", "medium", "high", "urgent"
- `custom_fields` (object, optional): Any additional data

**Returns:**
```json
{
  "success": true,
  "lead_id": "uuid",
  "status": "new",
  "automation_triggered": true,
  "message": "Lead captured. Auto-reply will be sent within 60 seconds."
}
```

**Example:**
```typescript
const result = await skill.createLead({
  email: "customer@example.com",
  name: "Max Mustermann",
  source: "chat_bot",
  custom_fields: { product: "saas_basic" }
});
```

### getLead

Retrieve lead details including full conversation history.

**Parameters:**
- `id` (string, required): Lead UUID

**Returns:** Lead object with `conversations` array and `reply_pending` boolean.

### listLeads

List leads with filtering options.

**Parameters:**
- `status` (string, optional): Filter by status
- `priority` (string, optional): Filter by priority
- `limit` (number, optional): Max results (default: 50)
- `dateFrom` (string, optional): ISO date filter

**Returns:** Array of leads and total count.

### updateStatus

Update lead lifecycle status.

**Parameters:**
- `id` (string, required): Lead UUID
- `status` (string, required): "qualified", "won", "lost", etc.
- `notes` (string, optional): Qualification notes

### addConversation

Add a manual reply or note to the lead thread.

**Parameters:**
- `leadId` (string, required): Lead UUID
- `content` (string, required): Message text
- `subject` (string, optional): Subject line

### getAutomationStatus

Check if the auto-reply email was successfully sent.

**Parameters:**
- `leadId` (string, required): Lead UUID

**Returns:**
```json
{
  "auto_reply_sent": true,
  "minutes_since_creation": 2,
  "automation_ok": true
}
```

## Usage Flow

1. **Capture:** When a user expresses interest, call `createLead()`
2. **Verify:** After 60-120 seconds, call `getAutomationStatus()` to confirm auto-reply
3. **Qualify:** During conversation, update status to "qualified" if interested
4. **Log:** Use `addConversation()` to store your agent responses

## Error Handling

Common errors:
- Invalid email format
- Duplicate lead (within 24h)
- Missing Supabase credentials
- Automation timeout (>5min without reply)

## Schema

Leads table:
- id, email, name, phone, source, status, priority
- custom_fields (JSON), metadata (JSON)
- first_reply_sent_at, created_at

Conversations table:
- id, lead_id, direction (inbound/outbound/automated)
- content, subject, channel, sent_at

## Tags

lead, crm, sales, automation, email, supabase

## Version

1.0.0

## [Additional Markdown]

### README.md

# Lead Inbox Automator - Clawd Skill

Central Lead Management mit automatischer Erstreaktion. Speichert Leads in Supabase, triggert Make.com Automation für Auto-Reply Emails.

## Features

- **Lead Capture**: Erfasse Leads aus Clawd-Konversationen
- **Auto-Reply Automation**: Integriert mit Make.com für automatische Antworten
- **Status Tracking**: new → replied → qualified → won/lost
- **Multi-Org Support**: Datenisolation via RLS
- **Konversationsverlauf**: Vollständige Kommunikationshistorie
- **Deduplication**: Automatische Erkennung von Duplikaten (24h)

## Installation

```bash
npx clawdhub install lead-inbox-automator
```

## Konfiguration

Benötigte Umgebungsvariablen:

```bash
SUPABASE_URL=https://dein-projekt.supabase.co
SUPABASE_SERVICE_ROLE_KEY=eyJ...  # Service Role, nicht Anon Key!
ORG_ID=550e8400-e29b-41d4-a716-446655440000  # Deine Org UUID
```

## Schnellstart

```typescript
import LeadSkill from 'lead-inbox-automator'

const leadSystem = new LeadSkill({
  supabaseUrl: process.env.SUPABASE_URL,
  supabaseKey: process.env.SUPABASE_SERVICE_ROLE_KEY,
  orgId: process.env.ORG_ID,
  defaultPriority: 'high'
})

// 1. Lead aus Konversation erstellen
const result = await leadSystem.createLead({
  email: user.email,
  name: user.name,
  source: 'clawd_chat',
  custom_fields: {
    initial_request: user.message,
    product_interest: 'saas_basic'
  }
})

// 2. Status prüfen (nach 2 Minuten)
const status = await leadSystem.getAutomationStatus(result.lead_id)
if (!status.automation_ok) {
  console.error('Automation hat nicht getriggert!')
}

// 3. Lead qualifizieren
await leadSystem.updateStatus(result.lead_id, 'qualified', 'Kunde hat Budget bestätigt')
```

## Methoden

### createLead(input)
Erstellt neuen Lead und triggered Automation.

```typescript
const lead = await leadSystem.createLead({
  email: "max@firma.de",
  name: "Max Mustermann",
  phone: "+49 123 456",
  source: "landing_page",
  priority: "high",
  custom_fields: { campaign: "summer_2024" }
})
// Return: { success, lead_id, status, automation_triggered, message }
```

### getLead(id)
Holt Lead inkl. Konversationen.

```typescript
const lead = await leadSystem.getLead('uuid-hier')
// lead.conversations[], lead.reply_pending
```

### listLeads(filters)
Liste mit Filterung.

```typescript
const { leads, count } = await leadSystem.listLeads({
  status: 'new',
  priority: 'high',
  limit: 10
})
```

### updateStatus(id, status, notes)
Status-Update während Konversation.

```typescript
await leadSystem.updateStatus('uuid', 'qualified', 'Hat Interesse bestätigt')
```

### addConversation(leadId, content, subject)
Manuelle Nachricht hinzufügen.

```typescript
await leadSystem.addConversation(
  'uuid',
  'Hier ist die Information die Sie angefordert haben...',
  'Details zu unserem Produkt'
)
```

### getAutomationStatus(leadId)
Prüft ob Auto-Reply gesendet wurde.

```typescript
const status = await leadSystem.getAutomationStatus('uuid')
// { auto_reply_sent, minutes_since_creation, automation_ok }
```

## Datenbank Schema

Voraussetzung: Supabase Tabellen (siehe Hauptsystem-Doku)

- `leads` - Haupttabelle
- `conversations` - Nachrichtenverlauf
- `orgs` - Mandantenisolation

## Automation Flow

```
Clawd Agent → createLead() → Supabase (status: new)
                                   ↓
                            Make.com Webhook (实时)
                                   ↓
                        Resend Email API
                                   ↓
                        Supabase Update (status: replied)
                                   ↓
                        Next.js Dashboard (sichtbar)
```

## Error Handling

```typescript
try {
  await leadSystem.createLead({ email: 'ungültig' })
} catch (err) {
  // "Invalid email format" oder "Lead creation failed: ..."
}
```

## Best Practices

1. **Immer checken**: Nutze `leadExists()` vor `createLead()` wenn du keine Duplikate willst
2. **Polling**: Warte 60-120 Sekunden dann `getAutomationStatus()` prüfen
3. **Qualifizierung**: Setze Status auf 'qualified' sobald der Kunde ernsthaftes Interesse zeigt
4. **Konversationen**: Logge alle Agent-Antworten mit `addConversation()`

## Support

Bei Problemen mit Auto-Reply:
1. Supabase → logs prüfen
2. Make.com → Scenario execution history
3. Resend → Delivery logs

## Lizenz

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "big-roman123",
  "slug": "sales-bot",
  "displayName": "lead-generating",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769552933811,
    "commit": "https://github.com/clawdbot/skills/commit/b43d1ebe85ac2f0b897245de5a7e3bbc9566a1f8"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "lead-inbox-skill",
  "version": "1.0.0",
  "description": "Central Lead Inbox with auto-reply automation for Clawd agents",
  "main": "src/api.ts",
  "types": "src/api.ts",
  "keywords": [
    "clawd",
    "lead",
    "crm",
    "automation",
    "sales"
  ],
  "author": "Developer",
  "license": "MIT",
  "dependencies": {
    "@supabase/supabase-js": "^2.39.0"
  },
  "devDependencies": {
    "typescript": "^5.3.0"
  }
}
```

### schemas/conversation.json

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "Conversation",
  "type": "object",
  "required": [
    "lead_id",
    "org_id",
    "content",
    "direction"
  ],
  "properties": {
    "id": {
      "type": "string",
      "format": "uuid",
      "description": "Auto-generated message UUID"
    },
    "lead_id": {
      "type": "string",
      "format": "uuid",
      "description": "Reference to parent lead"
    },
    "org_id": {
      "type": "string",
      "format": "uuid",
      "description": "Organization UUID for RLS"
    },
    "direction": {
      "type": "string",
      "enum": [
        "inbound",
        "outbound",
        "automated"
      ],
      "description": "Message flow direction - automated = system generated"
    },
    "channel": {
      "type": "string",
      "enum": [
        "email",
        "web",
        "api",
        "phone",
        "chat"
      ],
      "default": "api",
      "description": "Communication channel"
    },
    "subject": {
      "type": [
        "string",
        "null"
      ],
      "description": "Message subject line"
    },
    "content": {
      "type": "string",
      "minLength": 1,
      "description": "Message body text"
    },
    "sent_at": {
      "type": "string",
      "format": "date-time",
      "description": "When message was sent"
    },
    "opened_at": {
      "type": [
        "string",
        "null"
      ],
      "format": "date-time",
      "description": "When email was opened (tracking)"
    },
    "metadata": {
      "type": "object",
      "description": "Additional data (automation_id, template_used, etc.)",
      "additionalProperties": true
    }
  }
}
```

### schemas/lead.json

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "Lead",
  "type": "object",
  "required": [
    "email",
    "org_id"
  ],
  "properties": {
    "id": {
      "type": "string",
      "format": "uuid",
      "description": "Auto-generated UUID by Supabase"
    },
    "email": {
      "type": "string",
      "format": "email",
      "description": "Primary contact email - used for auto-reply"
    },
    "name": {
      "type": [
        "string",
        "null"
      ],
      "description": "Contact person full name"
    },
    "phone": {
      "type": [
        "string",
        "null"
      ],
      "description": "Optional phone number"
    },
    "source": {
      "type": "string",
      "enum": [
        "web",
        "api",
        "phone",
        "manual",
        "clawd_agent",
        "chatbot",
        "landing_page"
      ],
      "default": "clawd_agent",
      "description": "Lead origin channel"
    },
    "status": {
      "type": "string",
      "enum": [
        "new",
        "replied",
        "qualified",
        "lost",
        "won"
      ],
      "default": "new",
      "description": "Lead lifecycle status - automation triggers on 'new'"
    },
    "priority": {
      "type": "string",
      "enum": [
        "low",
        "medium",
        "high",
        "urgent"
      ],
      "default": "medium",
      "description": "Processing priority"
    },
    "org_id": {
      "type": "string",
      "format": "uuid",
      "description": "Organization UUID - data isolation boundary"
    },
    "custom_fields": {
      "type": "object",
      "description": "Flexible JSON storage for agent-specific data",
      "additionalProperties": true
    },
    "metadata": {
      "type": "object",
      "description": "System metadata (IP, user agent, etc.)",
      "additionalProperties": true
    },
    "first_reply_sent_at": {
      "type": [
        "string",
        "null"
      ],
      "format": "date-time",
      "description": "Timestamp when automation sent first response"
    },
    "last_contact_at": {
      "type": [
        "string",
        "null"
      ],
      "format": "date-time",
      "description": "Last interaction timestamp"
    },
    "created_at": {
      "type": "string",
      "format": "date-time",
      "description": "Record creation timestamp"
    },
    "updated_at": {
      "type": "string",
      "format": "date-time",
      "description": "Record last update timestamp"
    }
  }
}
```

### skill.json

```json
{
  "name": "lead-inbox-automator",
  "version": "1.0.0",
  "description": "Central Lead Inbox with auto-reply automation. Capture leads, track status, send automated responses via Make.com integration.",
  "runtime": "node18",
  "entry": "src/api.ts",
  "config": {
    "schema": {
      "supabaseUrl": {
        "type": "string",
        "description": "Supabase Project URL (e.g., https://xyz.supabase.co)",
        "required": true,
        "format": "url"
      },
      "supabaseKey": {
        "type": "string",
        "description": "Supabase Service Role Key (NOT the anon key!)",
        "required": true,
        "secret": true
      },
      "orgId": {
        "type": "string",
        "description": "Organization UUID for multi-tenancy isolation",
        "required": true,
        "format": "uuid"
      },
      "defaultPriority": {
        "type": "string",
        "enum": [
          "low",
          "medium",
          "high",
          "urgent"
        ],
        "default": "medium",
        "description": "Default priority for new leads",
        "required": false
      }
    }
  },
  "capabilities": [
    "lead.create",
    "lead.read",
    "lead.update",
    "lead.list",
    "lead.delete",
    "conversation.add",
    "automation.status"
  ],
  "hooks": {
    "postInstall": "echo 'Configure SUPABASE_URL, SUPABASE_KEY, and ORG_ID in your environment'",
    "preUninstall": "echo 'Cleaning up lead-inbox connections'"
  }
}
```

### src/api.ts

```typescript
import { createClient, SupabaseClient, PostgrestError } from '@supabase/supabase-js'

/**
 * Configuration interface for LeadInboxSkill
 */
export interface SkillConfig {
  supabaseUrl: string
  supabaseKey: string
  orgId: string
  defaultPriority?: 'low' | 'medium' | 'high' | 'urgent'
}

/**
 * Lead data structure
 */
export interface Lead {
  id: string
  email: string
  name?: string | null
  phone?: string | null
  source: string
  status: 'new' | 'replied' | 'qualified' | 'lost' | 'won'
  priority: 'low' | 'medium' | 'high' | 'urgent'
  org_id: string
  custom_fields?: Record<string, any>
  metadata?: Record<string, any>
  first_reply_sent_at?: string | null
  last_contact_at?: string | null
  created_at: string
  updated_at: string
}

/**
 * Conversation/Message structure
 */
export interface Conversation {
  id: string
  lead_id: string
  org_id: string
  direction: 'inbound' | 'outbound' | 'automated'
  channel: 'email' | 'web' | 'api' | 'phone' | 'chat'
  subject?: string | null
  content: string
  sent_at: string
  opened_at?: string | null
  metadata?: Record<string, any>
}

/**
 * Lead creation input
 */
export interface CreateLeadInput {
  email: string
  name?: string
  phone?: string
  source?: string
  priority?: 'low' | 'medium' | 'high' | 'urgent'
  custom_fields?: Record<string, any>
  metadata?: Record<string, any>
}

/**
 * LeadInboxSkill - Main class for Clawd integration
 * Handles lead capture, automation triggering, and conversation tracking
 */
export class LeadInboxSkill {
  private supabase: SupabaseClient
  private orgId: string
  private defaultPriority: string

  /**
   * Initialize the skill with Supabase credentials
   */
  constructor(config: SkillConfig) {
    if (!config.supabaseUrl || !config.supabaseKey || !config.orgId) {
      throw new Error('Missing required config: supabaseUrl, supabaseKey, orgId')
    }

    this.supabase = createClient(config.supabaseUrl, config.supabaseKey, {
      auth: { persistSession: false }
    })
    this.orgId = config.orgId
    this.defaultPriority = config.defaultPriority || 'medium'
  }

  /**
   * Create new lead and trigger automation workflow
   * Automation (Make.com) will pick this up via webhook and send auto-reply
   */
  async createLead(input: CreateLeadInput): Promise<{
    success: boolean
    lead_id: string
    status: string
    automation_triggered: boolean
    message: string
  }> {
    try {
      // Validate email
      if (!this.isValidEmail(input.email)) {
        throw new Error('Invalid email format')
      }

      // Check for duplicate in last 24h (optional deduplication)
      const { data: existing } = await this.supabase
        .from('leads')
        .select('id, created_at')
        .eq('email', input.email.toLowerCase())
        .eq('org_id', this.orgId)
        .gt('created_at', new Date(Date.now() - 86400000).toISOString())
        .maybeSingle()

      if (existing) {
        return {
          success: true,
          lead_id: existing.id,
          status: 'duplicate',
          automation_triggered: false,
          message: 'Lead already exists (created within last 24h). Skipping automation.'
        }
      }

      // Create lead
      const { data: lead, error } = await this.supabase
        .from('leads')
        .insert({
          email: input.email.toLowerCase(),
          name: input.name || null,
          phone: input.phone || null,
          org_id: this.orgId,
          source: input.source || 'clawd_agent',
          status: 'new',
          priority: input.priority || this.defaultPriority,
          custom_fields: input.custom_fields || {},
          metadata: {
            ...input.metadata,
            user_agent: 'clawd-agent/1.0',
            created_via: 'api'
          }
        })
        .select()
        .single()

      if (error) throw error
      if (!lead) throw new Error('Lead created but no data returned')

      // Trigger Make.com webhook manually if needed (optional)
      // Note: Usually Supabase webhooks handle this automatically

      return {
        success: true,
        lead_id: lead.id,
        status: lead.status,
        automation_triggered: true,
        message: `Lead captured successfully. Automation triggered (Lead ID: ${lead.id}). Auto-reply will be sent within 60 seconds.`
      }

    } catch (error) {
      throw new Error(`Lead creation failed: ${error instanceof Error ? error.message : 'Unknown error'}`)
    }
  }

  /**
   * Retrieve lead with full conversation history
   */
  async getLead(id: string): Promise<Lead & { 
    conversations: Conversation[] 
    reply_pending: boolean 
  }> {
    try {
      // Get lead
      const { data: lead, error: leadError } = await this.supabase
        .from('leads')
        .select('*')
        .eq('id', id)
        .eq('org_id', this.orgId)
        .single()

      if (leadError) throw new Error(`Lead not found: ${leadError.message}`)
      if (!lead) throw new Error('Lead not found')

      // Get conversations
      const { data: conversations, error: convError } = await this.supabase
        .from('conversations')
        .select('*')
        .eq('lead_id', id)
        .eq('org_id', this.orgId)
        .order('sent_at', { ascending: true })

      if (convError) throw convError

      return {
        ...lead,
        conversations: conversations || [],
        reply_pending: !lead.first_reply_sent_at,
      }

    } catch (error) {
      throw error
    }
  }

  /**
   * Quick check if lead exists
   */
  async leadExists(email: string): Promise<{ exists: boolean; lead_id?: string; status?: string }> {
    const { data, error } = await this.supabase
      .from('leads')
      .select('id, status')
      .eq('email', email.toLowerCase())
      .eq('org_id', this.orgId)
      .maybeSingle()

    if (error) throw error

    return {
      exists: !!data,
      lead_id: data?.id,
      status: data?.status
    }
  }

  /**
   * Update lead status (qualified, won, lost, etc.)
   * Use this when your agent qualifies the lead during conversation
   */
  async updateStatus(
    id: string, 
    status: 'new' | 'replied' | 'qualified' | 'lost' | 'won',
    notes?: string
  ): Promise<{ success: boolean; lead: Lead }> {
    const validStatuses = ['new', 'replied', 'qualified', 'lost', 'won']

    if (!validStatuses.includes(status)) {
      throw new Error(`Invalid status. Must be one of: ${validStatuses.join(', ')}`)
    }

    const updates: any = { 
      status, 
      updated_at: new Date().toISOString() 
    }

    // If providing notes, add to custom_fields
    if (notes) {
      const { data: current } = await this.supabase
        .from('leads')
        .select('custom_fields')
        .eq('id', id)
        .single()

      updates.custom_fields = {
        ...current?.custom_fields,
        agent_notes: notes,
        last_status_update: new Date().toISOString()
      }
    }

    const { data, error } = await this.supabase
      .from('leads')
      .update(updates)
      .eq('id', id)
      .eq('org_id', this.orgId)
      .select()
      .single()

    if (error) throw error

    return { success: true, lead: data }
  }

  /**
   * List leads with optional filtering
   * Good for "show me all unqualified leads from today"
   */
  async listLeads(filters?: {
    status?: 'new' | 'replied' | 'qualified' | 'lost' | 'won'
    priority?: 'low' | 'medium' | 'high' | 'urgent'
    source?: string
    limit?: number
    offset?: number
    dateFrom?: string  // ISO date
    dateTo?: string    // ISO date
  }): Promise<{
    leads: Lead[]
    count: number
    filters_applied: typeof filters
  }> {
    let query = this.supabase
      .from('leads')
      .select('*', { count: 'exact' })
      .eq('org_id', this.orgId)
      .order('created_at', { ascending: false })

    // Apply filters
    if (filters?.status) {
      query = query.eq('status', filters.status)
    }
    if (filters?.priority) {
      query = query.eq('priority', filters.priority)
    }
    if (filters?.source) {
      query = query.eq('source', filters.source)
    }
    if (filters?.dateFrom) {
      query = query.gte('created_at', filters.dateFrom)
    }
    if (filters?.dateTo) {
      query = query.lte('created_at', filters.dateTo)
    }

    // Pagination
    const limit = filters?.limit || 50
    const offset = filters?.offset || 0
    query = query.range(offset, offset + limit - 1)

    const { data, error, count } = await query

    if (error) throw error

    return {
      leads: data || [],
      count: count || 0,
      filters_applied: filters || {}
    }
  }

  /**
   * Delete lead (use with caution)
   */
  async deleteLead(id: string): Promise<{ success: boolean; deleted_id: string }> {
    const { error } = await this.supabase
      .from('leads')
      .delete()
      .eq('id', id)
      .eq('org_id', this.orgId)

    if (error) throw error

    return { success: true, deleted_id: id }
  }

  /**
   * Add conversation message (manual reply from agent)
   */
  async addConversation(
    leadId: string, 
    content: string, 
    subject?: string,
    metadata?: Record<string, any>
  ): Promise<{ 
    success: boolean
    conversation_id: string
    lead_updated: boolean 
  }> {
    try {
      // Verify lead exists
      const { data: leadCheck, error: checkError } = await this.supabase
        .from('leads')
        .select('id')
        .eq('id', leadId)
        .eq('org_id', this.orgId)
        .single()

      if (checkError || !leadCheck) {
        throw new Error('Lead not found or access denied')
      }

      // Insert conversation
      const { data: conv, error: convError } = await this.supabase
        .from('conversations')
        .insert({
          lead_id: leadId,
          org_id: this.orgId,
          content,
          subject: subject || null,
          direction: 'outbound',
          channel: 'api',
          metadata: {
            ...metadata,
            added_by: 'clawd_agent',
            timestamp: new Date().toISOString()
          }
        })
        .select()
        .single()

      if (convError) throw convError

      // Update lead timestamp
      const { error: updateError } = await this.supabase
        .from('leads')
        .update({ 
          last_contact_at: new Date().toISOString(),
          status: 'replied',
          updated_at: new Date().toISOString()
        })
        .eq('id', leadId)

      if (updateError) throw updateError

      return {
        success: true,
        conversation_id: conv.id,
        lead_updated: true
      }

    } catch (error) {
      throw new Error(`Failed to add conversation: ${error instanceof Error ? error.message : 'Unknown error'}`)
    }
  }

  /**
   * Check automation status - useful for polling
   * Returns whether auto-reply was sent and how long ago
   */
  async getAutomationStatus(leadId: string): Promise<{
    lead_id: string
    status: string
    auto_reply_sent: boolean
    auto_reply_sent_at?: string
    minutes_since_creation: number
    minutes_since_reply?: number
    automation_ok: boolean  // false if >5min and no reply (potential error)
  }> {
    const { data, error } = await this.supabase
      .from('leads')
      .select('status, first_reply_sent_at, created_at')
      .eq('id', leadId)
      .eq('org_id', this.orgId)
      .single()

    if (error) throw error

    const now = Date.now()
    const created = new Date(data.created_at).getTime()
    const minutesSinceCreation = Math.round((now - created) / 60000)

    let minutesSinceReply: number | undefined
    if (data.first_reply_sent_at) {
      minutesSinceReply = Math.round((now - new Date(data.first_reply_sent_at).getTime()) / 60000)
    }

    // Alert if > 5 minutes and no auto-reply (Make.com might be down)
    const automationOk = data.first_reply_sent_at ? true : minutesSinceCreation < 5

    return {
      lead_id: leadId,
      status: data.status,
      auto_reply_sent: !!data.first_reply_sent_at,
      auto_reply_sent_at: data.first_reply_sent_at,
      minutes_since_creation: minutesSinceCreation,
      minutes_since_reply: minutesSinceReply,
      automation_ok: automationOk
    }
  }

  /**
   * Get analytics/stats for dashboard
   */
  async getStats(timeframe: 'today' | 'week' | 'month' = 'today'): Promise<{
    total_leads: number
    by_status: Record<string, number>
    by_source: Record<string, number>
    auto_reply_rate: number  // percentage
  }> {
    const timeframes = {
      today: new Date(Date.now() - 86400000).toISOString(),
      week: new Date(Date.now() - 604800000).toISOString(),
      month: new Date(Date.now() - 2592000000).toISOString()
    }

    const { data, error } = await this.supabase
      .from('leads')
      .select('status, source, first_reply_sent_at')
      .eq('org_id', this.orgId)
      .gte('created_at', timeframes[timeframe])

    if (error) throw error

    const stats = {
      total_leads: data.length,
      by_status: {} as Record<string, number>,
      by_source: {} as Record<string, number>,
      auto_reply_rate: 0
    }

    let autoReplies = 0

    data.forEach(lead => {
      stats.by_status[lead.status] = (stats.by_status[lead.status] || 0) + 1
      stats.by_source[lead.source] = (stats.by_source[lead.source] || 0) + 1
      if (lead.first_reply_sent_at) autoReplies++
    })

    stats.auto_reply_rate = data.length > 0 ? Math.round((autoReplies / data.length) * 100) : 0

    return stats
  }

  /**
   * Private helper: Email validation
   */
  private isValidEmail(email: string): boolean {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
    return re.test(email)
  }
}

export default LeadInboxSkill
```

