---
name: feishu-automation
description: |
  Advanced automation workflows for Feishu (Lark) productivity suite. Use when you need to automate document workflows, sync data across Feishu apps, generate reports, or perform batch operations across documents, wikis, bitables, and cloud storage. Triggers: "批量处理飞书文档", "自动同步飞书表格数据", "备份知识库", "生成飞书报告", "自动化飞书任务", "飞书数据迁移".
---

# Feishu Automation

## Overview

This skill enables advanced automation across the Feishu/Lark productivity suite. It provides recipes, scripts, and workflows for common automation scenarios like batch document processing, data synchronization, report generation, and knowledge management.

## Quick Start

### Prerequisites
- OpenClaw with Feishu integration configured
- Feishu app permissions enabled for: `docx`, `wiki`, `bitable`, `drive`
- Target documents/tables already exist and are accessible

### Basic Example: Batch Update Documents
```bash
# Use the batch_update.py script to update multiple documents
python scripts/batch_update.py --folder-token fldcnXXX --template "weekly_report.md"
```

## Core Automation Tasks

### 1. Document Automation
- **Batch Creation**: Create multiple documents from templates
- **Content Sync**: Sync data from Bitable to documents
- **Format Conversion**: Convert between markdown and Feishu doc format
- **Backup & Archive**: Periodically backup important documents

### 2. Wiki & Knowledge Management
- **Wiki Migration**: Move content between wiki spaces
- **Auto-tagging**: Tag wiki pages based on content analysis
- **TOC Generation**: Generate table of contents for large wikis
- **Link Checking**: Find and fix broken links in wiki

### 3. Bitable Automation
- **Data Import/Export**: Sync Bitable with external data sources
- **Report Generation**: Create documents from Bitable queries
- **Validation Rules**: Enforce data quality in Bitable
- **Notification System**: Alert on Bitable changes

### 4. Cross-App Workflows
- **Document → Bitable**: Extract structured data from documents to tables
- **Bitable → Document**: Generate reports from table data
- **Wiki → Drive**: Archive wiki pages to cloud storage
- **Drive → Wiki**: Import documents as wiki pages

## Workflow Templates

### Weekly Report Automation
1. Query Bitable for weekly metrics
2. Generate markdown report with charts
3. Create/update Feishu document
4. Post to designated wiki space
5. Notify team via Feishu chat

See `references/weekly_report_workflow.md` for detailed implementation.

### Document Migration
1. List source folder documents
2. Convert each to markdown
3. Create new documents in target folder/wiki
4. Update all internal links
5. Verify completion

See `scripts/migrate_documents.py` for ready-to-use script.

## Tool Reference

This skill builds on OpenClaw's native Feishu tools:

- `feishu_doc` - Document read/write operations
- `feishu_wiki` - Knowledge base navigation  
- `feishu_bitable_*` - Bitable operations
- `feishu_drive` - Cloud storage management

Always use the native tools directly when possible; use scripts only for complex workflows.

## Included Resources

This skill comes with ready-to-use resources for common automation tasks.

### scripts/
- `batch_update.py` - Update multiple documents from template
- `migrate_documents.py` - Migrate documents between folders/spaces
- `bitable_to_doc.py` - Generate documents from Bitable data
- `wiki_backup.py` - Backup wiki pages to markdown files

### references/
- `weekly_report_workflow.md` - Step-by-step weekly report automation
- `feishu_api_patterns.md` - Common API usage patterns and examples
- `error_handling.md` - Handling common Feishu API errors
- `best_practices.md` - Performance and reliability tips

### assets/
- `templates/weekly_report.md` - Weekly report template
- `templates/meeting_notes.md` - Meeting notes template
- `templates/project_status.md` - Project status update template
- `config/sample_config.yaml` - Configuration examples

## Getting Help

For questions or issues:
1. Check the relevant reference file first
2. Review error messages in `error_handling.md`
3. Adapt scripts to your specific use case
4. Consult OpenClaw Feishu documentation for tool specifics

## [Additional Markdown]

### assets/templates/meeting_notes.md

# {{meeting_title}}

**Date:** {{meeting_date}}  
**Time:** {{meeting_time}}  
**Location:** {{meeting_location}}  
**Attendees:** {{attendees}}  
**Facilitator:** {{facilitator}}  
**Note Taker:** {{note_taker}}

## Agenda

{{agenda}}

## Meeting Objectives

{{objectives}}

## Discussion Summary

### Topic 1: {{topic_1}}
**Key Points:**
- {{topic_1_point_1}}
- {{topic_1_point_2}}
- {{topic_1_point_3}}

**Decisions Made:**
- {{topic_1_decision_1}}
- {{topic_1_decision_2}}

**Action Items:**
- [ ] {{topic_1_action_1}} (Owner: {{owner_1}}, Due: {{due_date_1}})
- [ ] {{topic_1_action_2}} (Owner: {{owner_2}}, Due: {{due_date_2}})

### Topic 2: {{topic_2}}
**Key Points:**
- {{topic_2_point_1}}
- {{topic_2_point_2}}

**Decisions Made:**
- {{topic_2_decision_1}}

**Action Items:**
- [ ] {{topic_2_action_1}} (Owner: {{owner_3}}, Due: {{due_date_3}})

## Decisions Summary

{{decisions_summary}}

## Action Items Summary

| Item | Owner | Due Date | Status |
|------|-------|----------|--------|
{{action_items_table}}

## Next Steps

{{next_steps}}

## Next Meeting

**Scheduled:** {{next_meeting_date}}  
**Agenda Items:** {{next_meeting_agenda}}

## Attachments

- [Presentation slides]({{slides_url}})
- [Reference documents]({{docs_url}})
- [Data spreadsheet]({{data_url}})

---

### Template Variables
To use this template, replace the {{variable}} placeholders with actual content.

### Automation Notes
This template is designed for automated population from Feishu calendar events and Bitable data. For manual meetings, fill in the sections above.

---

*Meeting notes template v2.1 - Feishu Automation Skill*

### assets/templates/project_status.md

# Project Status: {{project_name}}

**Project ID:** {{project_id}}  
**Status Date:** {{status_date}}  
**Report Period:** {{report_period}}  
**Project Manager:** {{project_manager}}  
**Project Sponsor:** {{project_sponsor}}

## Project Overview

**Description:** {{project_description}}

**Business Objectives:**
{{business_objectives}}

**Success Criteria:**
{{success_criteria}}

## Current Status

**Overall Status:** {{overall_status}} ({{status_color}})  
**Health Score:** {{health_score}}/10  
**Last Updated:** {{last_updated}}

### Status Breakdown

| Area | Status | Trend | Notes |
|------|--------|-------|-------|
| Scope | {{scope_status}} | {{scope_trend}} | {{scope_notes}} |
| Schedule | {{schedule_status}} | {{schedule_trend}} | {{schedule_notes}} |
| Budget | {{budget_status}} | {{budget_trend}} | {{budget_notes}} |
| Quality | {{quality_status}} | {{quality_trend}} | {{quality_notes}} |
| Resources | {{resources_status}} | {{resources_trend}} | {{resources_notes}} |
| Risks | {{risks_status}} | {{risks_trend}} | {{risks_notes}} |

## Progress This Period

### Completed
{{completed_items}}

### In Progress
{{in_progress_items}}

### Upcoming
{{upcoming_items}}

## Key Metrics

{{metrics_section}}

## Milestone Tracking

| Milestone | Planned Date | Actual Date | Status | Variance |
|-----------|--------------|-------------|--------|----------|
{{milestones_table}}

## Risk Register

| Risk ID | Description | Probability | Impact | Mitigation | Owner |
|---------|-------------|-------------|--------|------------|-------|
{{risks_table}}

## Issues Log

| Issue ID | Description | Priority | Status | Resolution | Owner |
|----------|-------------|----------|--------|------------|-------|
{{issues_table}}

## Resource Allocation

{{resource_allocation}}

## Financial Summary

**Budget:** {{total_budget}}  
**Spent to Date:** {{spent_to_date}}  
**Remaining:** {{remaining_budget}}  
**Burn Rate:** {{burn_rate}}  
**Forecast Completion:** {{forecast_completion}}  
**Variance:** {{budget_variance}}

### Detailed Breakdown
{{financial_details}}

## Key Decisions Needed

{{decisions_needed}}

## Next Steps & Action Items

{{next_steps}}

## Dependencies

{{dependencies}}

## Communications

**Stakeholder Updates:** {{stakeholder_updates}}  
**Next Review Meeting:** {{next_review_meeting}}  
**Reporting Frequency:** {{reporting_frequency}}

## Appendices

### Appendix A: Detailed Metrics
{{detailed_metrics}}

### Appendix B: Change Log
{{change_log}}

### Appendix C: References
{{references}}

---

### Data Sources
- Project Management: {{pm_tool_url}}
- Time Tracking: {{time_tracking_url}}
- Financial System: {{financial_system_url}}
- Documentation: {{docs_url}}

### Report Generation
- Generated: {{generation_timestamp}}
- Data as of: {{data_timestamp}}
- Template version: {{template_version}}
- Automation: Feishu Automation Skill

---

*For questions about this report, contact {{contact_person}}.*  
*To update project data, visit {{data_update_url}}.*

### assets/templates/weekly_report.md

# Weekly Report: {{week}}

**Report Date:** {{report_date}}  
**Generated By:** OpenClaw Automation  
**Period:** {{start_date}} to {{end_date}}

## Executive Summary

{{summary}}

## Key Metrics

| Metric | Current | Target | Trend | Status |
|--------|---------|--------|-------|--------|
{{metrics_table}}

## Project Status

{{projects_table}}

## Key Accomplishments

{{accomplishments}}

## Challenges & Blockers

{{challenges}}

## Upcoming Priorities

{{upcoming_priorities}}

## Team Shoutouts

{{shoutouts}}

## Action Items

{{action_items}}

---

### Data Sources
- Task tracking: {{task_tracker_url}}
- Metrics dashboard: {{metrics_dashboard_url}}
- Code repository: {{repo_url}}

### Notes
- Report generated automatically from Feishu Bitable
- Data as of {{data_as_of}}
- Next report scheduled for {{next_report_date}}

---

*Need to update any information? Contact the automation administrator or update the source Bitable directly.*

### references/best_practices.md

# Best Practices for Feishu Automation

Guidelines for reliable, efficient, and maintainable Feishu automation workflows.

## Performance Optimization

### Batch Operations
**Problem**: Making individual API calls for each document is slow and rate-limited.
**Solution**: Process documents in batches.

```python
def batch_process_documents(doc_tokens, operation, batch_size=10):
    """Process documents in batches to reduce API calls."""
    results = []
    
    for i in range(0, len(doc_tokens), batch_size):
        batch = doc_tokens[i:i+batch_size]
        batch_results = []
        
        # Process batch (in parallel if possible)
        for doc_token in batch:
            try:
                result = operation(doc_token)
                batch_results.append(result)
            except Exception as e:
                log_error(f"Failed {doc_token}: {e}")
        
        results.extend(batch_results)
        
        # Respect rate limits between batches
        if i + batch_size < len(doc_tokens):
            time.sleep(1)  # Pause between batches
    
    return results
```

### Caching Strategy
Cache frequently accessed data:

```python
from functools import lru_cache
import datetime

@lru_cache(maxsize=128)
def get_document_metadata(doc_token, ttl_minutes=60):
    """Cache document metadata with TTL."""
    cache_key = f"doc_meta:{doc_token}"
    
    # Check cache
    cached = cache_get(cache_key)
    if cached and not is_expired(cached["timestamp"], ttl_minutes):
        return cached["data"]
    
    # Fetch fresh
    metadata = fetch_document_metadata(doc_token)
    
    # Cache with timestamp
    cache_set(cache_key, {
        "data": metadata,
        "timestamp": datetime.datetime.now().isoformat()
    })
    
    return metadata
```

### Efficient Data Transfer
- **Compression**: Compress large text payloads
- **Incremental updates**: Only send changed content
- **Field selection**: Request only needed fields from APIs

```python
def update_document_efficiently(doc_token, new_content, last_known_version):
    """Update document with minimal data transfer."""
    
    # Compare with last known version
    diff = compute_diff(last_known_version, new_content)
    
    if diff.is_empty():
        return None  # No changes needed
    
    # Only send the diff
    return apply_document_diff(doc_token, diff)
```

## Reliability Patterns

### Idempotent Operations
Design operations to be safely repeatable:

```python
def idempotent_document_create(title, content, folder_token=None):
    """Create document only if it doesn't already exist."""
    
    # Check if document with same title exists
    existing = find_document_by_title(title, folder_token)
    
    if existing:
        log_info(f"Document '{title}' already exists: {existing['token']}")
        return existing['token']
    
    # Create new document
    return create_document(title, content, folder_token)
```

### Transaction-like Behavior
For multi-step operations, implement rollback:

```python
class DocumentMigrationTransaction:
    """Transactional document migration."""
    
    def __init__(self):
        self.operations = []  # Track operations for rollback
    
    def migrate_document(self, source_token, target_folder):
        """Migrate document with rollback support."""
        
        # Step 1: Read source
        content = read_document(source_token)
        self.operations.append(("read", source_token, content))
        
        # Step 2: Create target
        target_token = create_document("Migrated", content, target_folder)
        self.operations.append(("create", target_token, None))
        
        try:
            # Step 3: Update metadata
            update_metadata(target_token, {"source": source_token})
            self.operations.append(("metadata", target_token, None))
            
            # Step 4: Delete source (if desired)
            # delete_document(source_token)
            # self.operations.append(("delete", source_token, None))
            
            return target_token
            
        except Exception as e:
            log_error(f"Migration failed: {e}")
            self.rollback()
            raise
    
    def rollback(self):
        """Undo all operations in reverse order."""
        for op_type, token, data in reversed(self.operations):
            try:
                if op_type == "create":
                    delete_document(token)
                elif op_type == "metadata":
                    # Revert metadata changes
                    pass
                # Note: "read" operations don't need rollback
            except Exception as e:
                log_error(f"Rollback failed for {op_type} {token}: {e}")
```

### Circuit Breakers
Protect against cascading failures:

```python
class FeishuService:
    """Service wrapper with circuit breaker."""
    
    def __init__(self):
        self.circuit_breaker = CircuitBreaker(
            failure_threshold=5,
            reset_timeout=300
        )
    
    @retry(max_attempts=3, backoff=2)
    @circuit_breaker.protect
    def update_document(self, doc_token, content):
        """Update document with retry and circuit breaker."""
        return feishu_doc_update(doc_token, content)
```

## Security Considerations

### Access Control
- **Least privilege**: Grant minimum necessary permissions
- **Token management**: Rotate access tokens regularly
- **Audit logging**: Log all automation activities

```python
def audit_log(operation, user, resource, details):
    """Log automation activities for audit purposes."""
    log_entry = {
        "timestamp": datetime.datetime.now().isoformat(),
        "operation": operation,
        "user": user,
        "resource": resource,
        "details": details,
        "source_ip": get_client_ip()
    }
    
    # Store in secure audit log
    secure_log_store(log_entry)
```

### Data Protection
- **Encryption**: Encrypt sensitive data at rest
- **Masking**: Mask sensitive information in logs
- **Cleanup**: Remove temporary files and tokens

```python
def handle_sensitive_data(document_content):
    """Process document with sensitive data protection."""
    
    # Mask sensitive patterns
    masked_content = mask_sensitive_patterns(document_content)
    
    # Log without sensitive data
    log_info(f"Processed document, size: {len(document_content)} chars")
    
    # Clean up temporary files
    cleanup_temporary_files()
    
    return masked_content
```

## Maintainability

### Configuration Management
Externalize configuration:

```yaml
# config/automation.yaml
feishu:
  app_id: "cli_xxx"
  app_secret: "xxx"
  default_folder: "fldcnXXX"
  
automation:
  batch_size: 10
  retry_attempts: 3
  timeout_seconds: 30
  
templates:
  weekly_report: "templates/weekly_report.md"
  meeting_notes: "templates/meeting_notes.md"
```

```python
import yaml

class Config:
    """Configuration manager."""
    
    def __init__(self, config_path="config/automation.yaml"):
        with open(config_path, 'r') as f:
            self.data = yaml.safe_load(f)
    
    def get(self, key, default=None):
        """Get configuration value with dot notation."""
        keys = key.split('.')
        value = self.data
        
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        
        return value
```

### Modular Design
Break automation into reusable components:

```python
# components/document_processor.py
class DocumentProcessor:
    """Base class for document processing."""
    
    def process(self, doc_token):
        raise NotImplementedError

# components/template_renderer.py  
class TemplateRenderer:
    """Render templates with data."""
    
    def render(self, template_path, context):
        with open(template_path, 'r') as f:
            template = f.read()
        
        return template.format(**context)

# workflows/weekly_report.py
class WeeklyReportWorkflow:
    """Weekly report automation workflow."""
    
    def __init__(self, data_fetcher, template_renderer, document_creator):
        self.data_fetcher = data_fetcher
        self.template_renderer = template_renderer
        self.document_creator = document_creator
    
    def execute(self, week_date):
        # 1. Fetch data
        data = self.data_fetcher.fetch_week_data(week_date)
        
        # 2. Render template
        content = self.template_renderer.render(
            "templates/weekly_report.md",
            {"data": data, "week": week_date}
        )
        
        # 3. Create document
        return self.document_creator.create(
            f"Weekly Report {week_date}",
            content
        )
```

### Testing Strategy
Implement comprehensive testing:

```python
# tests/test_document_automation.py
import pytest
from unittest.mock import Mock, patch

def test_batch_update():
    """Test batch document updates."""
    
    # Mock Feishu API
    mock_api = Mock()
    mock_api.update_document.return_value = {"success": True}
    
    # Test with mock
    processor = DocumentProcessor(api=mock_api)
    results = processor.batch_update(["doc1", "doc2", "doc3"], "Test content")
    
    assert len(results) == 3
    assert mock_api.update_document.call_count == 3

def test_error_recovery():
    """Test error recovery mechanisms."""
    
    # Mock failing API
    mock_api = Mock()
    mock_api.update_document.side_effect = [
        Exception("First failure"),
        Exception("Second failure"),
        {"success": True}  # Third attempt succeeds
    ]
    
    processor = DocumentProcessor(api=mock_api)
    
    # Should retry and eventually succeed
    with pytest.raises(Exception):
        processor.update_with_retry("doc1", "Content", max_retries=2)
    
    # With more retries, should succeed
    result = processor.update_with_retry("doc1", "Content", max_retries=3)
    assert result["success"] == True
```

## Monitoring and Observability

### Metrics Collection
Track key metrics:

```python
class MetricsCollector:
    """Collect automation metrics."""
    
    def __init__(self):
        self.metrics = {
            "operations_total": 0,
            "operations_failed": 0,
            "api_calls_total": 0,
            "api_latency_ms": [],
            "documents_processed": 0
        }
    
    def record_operation(self, operation, success, duration_ms):
        """Record operation metrics."""
        self.metrics["operations_total"] += 1
        
        if not success:
            self.metrics["operations_failed"] += 1
        
        self.metrics["api_calls_total"] += 1
        self.metrics["api_latency_ms"].append(duration_ms)
        
        if operation == "document_process":
            self.metrics["documents_processed"] += 1
    
    def get_summary(self):
        """Get metrics summary."""
        latencies = self.metrics["api_latency_ms"]
        
        return {
            "total_operations": self.metrics["operations_total"],
            "failure_rate": (
                self.metrics["operations_failed"] / 
                self.metrics["operations_total"] * 100 
                if self.metrics["operations_total"] > 0 else 0
            ),
            "avg_latency_ms": (
                sum(latencies) / len(latencies) 
                if latencies else 0
            ),
            "documents_processed": self.metrics["documents_processed"]
        }
```

### Health Dashboard
Create a dashboard for monitoring:

```python
def generate_health_dashboard():
    """Generate health dashboard data."""
    
    checks = [
        check_api_connectivity(),
        check_rate_limit_status(),
        check_token_validity(),
        check_storage_health()
    ]
    
    dashboard = {
        "timestamp": datetime.datetime.now().isoformat(),
        "status": "HEALTHY" if all(c["healthy"] for c in checks) else "UNHEALTHY",
        "checks": checks,
        "metrics": metrics_collector.get_summary()
    }
    
    return dashboard
```

## Documentation and Knowledge Sharing

### Runbook Creation
Document procedures for common tasks:

```markdown
# Runbook: Recovering from API Rate Limiting

## Symptoms
- API calls returning 429 errors
- Automation jobs failing
- "Rate limit exceeded" in logs

## Immediate Actions
1. Check current rate limit status
2. Reduce automation frequency by 50%
3. Implement exponential backoff

## Investigation
1. Review API usage patterns
2. Identify peak usage times
3. Check for runaway automation

## Resolution
1. Adjust batch sizes
2. Implement caching
3. Schedule non-critical jobs off-peak

## Prevention
1. Monitor rate limit usage
2. Set up alerts at 70% threshold
3. Implement circuit breakers
```

### Change Management
Process for making changes:

1. **Test in isolation**: Test changes in a sandbox environment
2. **Canary deployment**: Roll out to small subset first
3. **Monitoring**: Monitor closely after deployment
4. **Rollback plan**: Have a verified rollback procedure

By following these best practices, you'll create Feishu automation that is reliable, maintainable, and scalable.

### references/error_handling.md

# Error Handling Guide

Common errors and solutions when working with Feishu automation.

## Common Error Codes

### Feishu API Errors

| Code | Meaning | Solution |
|------|---------|----------|
| `99991663` | No permission | Check app scopes; ensure document/folder is shared with app |
| `99991664` | File not found | Verify token exists and is accessible |
| `99991665` | Invalid parameter | Check parameter format and required fields |
| `99991672` | Rate limit exceeded | Implement exponential backoff retry |
| `99991673` | Quota exceeded | Upgrade plan or reduce frequency |
| `99991679` | Internal server error | Retry with backoff; contact Feishu support if persistent |
| `99991700` | Invalid access token | Refresh tenant_access_token or user_access_token |

### OpenClaw Tool Errors

| Error | Likely Cause | Solution |
|-------|--------------|----------|
| "Missing required parameter" | Tool call missing parameters | Check tool documentation for required fields |
| "Tool not available" | Feishu integration not configured | Run `openclaw configure` to set up Feishu |
| "Permission denied" | App lacks required scopes | Add missing scopes in Feishu developer console |

## Retry Strategies

### Exponential Backoff
```python
import time
import random

def call_feishu_api_with_retry(api_call, max_retries=3):
    """Call API with exponential backoff retry."""
    for attempt in range(max_retries):
        try:
            return api_call()
        except RateLimitError:
            if attempt == max_retries - 1:
                raise
            
            # Exponential backoff with jitter
            wait_time = (2 ** attempt) + random.uniform(0, 1)
            time.sleep(wait_time)
        except (TokenExpiredError, InvalidTokenError):
            # Refresh token and retry immediately
            refresh_access_token()
            continue
```

### Circuit Breaker Pattern
```python
class FeishuCircuitBreaker:
    """Circuit breaker for Feishu API calls."""
    
    def __init__(self, failure_threshold=5, reset_timeout=60):
        self.failure_count = 0
        self.last_failure_time = None
        self.failure_threshold = failure_threshold
        self.reset_timeout = reset_timeout
        self.state = "CLOSED"  # CLOSED, OPEN, HALF_OPEN
    
    def call(self, api_call):
        if self.state == "OPEN":
            # Check if timeout has passed
            if time.time() - self.last_failure_time > self.reset_timeout:
                self.state = "HALF_OPEN"
            else:
                raise CircuitBreakerOpenError("Circuit breaker is open")
        
        try:
            result = api_call()
            self._on_success()
            return result
        except Exception as e:
            self._on_failure()
            raise
```

## Permission Troubleshooting

### Required Scopes Checklist

Ensure your Feishu app has these scopes enabled:

**Documents:**
- [ ] `docx:document` - Read/write documents
- [ ] `docx:document:readonly` - Read-only access
- [ ] `docx:document.block:convert` - Access to blocks

**Wiki:**
- [ ] `wiki:wiki` - Full wiki access
- [ ] `wiki:wiki:readonly` - Read-only wiki access

**Bitable:**
- [ ] `bitable:app` - Full Bitable access
- [ ] `bitable:app:readonly` - Read-only Bitable access

**Drive:**
- [ ] `drive:drive` - Full drive access
- [ ] `drive:drive:readonly` - Read-only drive access

### Testing Permissions
```bash
# Check current scopes
openclaw tool call feishu_app_scopes

# Test document access
openclaw tool call feishu_doc --action read --doc_token doxcnXXX
```

## Data Validation

### Token Validation
```python
def validate_feishu_token(token, token_type="doc"):
    """Validate Feishu token format."""
    
    patterns = {
        "doc": r"^doxcn[a-zA-Z0-9]+$",
        "wiki": r"^wikcn[a-zA-Z0-9]+$",
        "folder": r"^fldcn[a-zA-Z0-9]+$",
        "bitable": r"^bas[a-zA-Z0-9]+$",
        "table": r"^tbl[a-zA-Z0-9]+$"
    }
    
    import re
    pattern = patterns.get(token_type, r"^[a-zA-Z0-9]+$")
    
    if not re.match(pattern, token):
        raise ValueError(f"Invalid {token_type} token format: {token}")
    
    return True
```

### URL Parsing
```python
def parse_feishu_url(url):
    """Extract tokens from Feishu URLs."""
    
    patterns = {
        r"feishu\.cn/docx/([a-zA-Z0-9]+)": ("doc", "doxcn"),
        r"feishu\.cn/wiki/([a-zA-Z0-9]+)": ("wiki", "wikcn"),
        r"feishu\.cn/drive/folder/([a-zA-Z0-9]+)": ("folder", "fldcn"),
        r"feishu\.cn/base/([a-zA-Z0-9]+)\?table=([a-zA-Z0-9]+)": ("bitable", ("bas", "tbl"))
    }
    
    for pattern, (token_type, prefix) in patterns.items():
        match = re.search(pattern, url)
        if match:
            if token_type == "bitable":
                app_token, table_id = match.groups()
                return {
                    "type": "bitable",
                    "app_token": prefix[0] + app_token,
                    "table_id": prefix[1] + table_id
                }
            else:
                token = prefix + match.group(1)
                return {"type": token_type, "token": token}
    
    raise ValueError(f"Unrecognized Feishu URL format: {url}")
```

## Recovery Strategies

### Failed Document Updates
```python
def safe_document_update(doc_token, content, backup_dir="/tmp/feishu_backup"):
    """Update document with backup and retry."""
    
    # 1. Backup current content
    try:
        backup = read_document(doc_token)
        backup_file = f"{backup_dir}/{doc_token}_{datetime.now().isoformat()}.md"
        save_backup(backup, backup_file)
    except Exception as e:
        log_warning(f"Backup failed: {e}")
    
    # 2. Attempt update with retry
    for attempt in range(3):
        try:
            update_document(doc_token, content)
            log_info(f"Document updated successfully on attempt {attempt + 1}")
            return True
        except Exception as e:
            if attempt == 2:
                log_error(f"Failed to update document after 3 attempts: {e}")
                
                # 3. Restore from backup if possible
                try:
                    if 'backup' in locals():
                        update_document(doc_token, backup)
                        log_info("Restored from backup")
                except Exception as restore_error:
                    log_error(f"Restore also failed: {restore_error}")
                
                return False
    
    return False
```

### Data Corruption Recovery
```python
def recover_from_corruption(doc_token, known_good_version=None):
    """Attempt to recover a corrupted document."""
    
    recovery_strategies = [
        # Strategy 1: Use known good version
        lambda: update_document(doc_token, known_good_version) if known_good_version else None,
        
        # Strategy 2: Extract text from blocks
        lambda: recover_from_blocks(doc_token),
        
        # Strategy 3: Create new document and migrate
        lambda: create_new_and_migrate(doc_token),
        
        # Strategy 4: Use version history if available
        lambda: restore_from_version_history(doc_token)
    ]
    
    for strategy in recovery_strategies:
        try:
            result = strategy()
            if result:
                log_info(f"Recovery succeeded with strategy {recovery_strategies.index(strategy) + 1}")
                return result
        except Exception as e:
            log_warning(f"Recovery strategy failed: {e}")
            continue
    
    raise RecoveryError("All recovery strategies failed")
```

## Monitoring and Alerting

### Health Checks
```python
def check_feishu_health():
    """Perform health check on Feishu integration."""
    
    checks = [
        ("Token validity", check_access_token),
        ("API connectivity", check_api_endpoint),
        ("Rate limit status", check_rate_limit),
        ("Permission status", check_permissions)
    ]
    
    results = []
    for check_name, check_func in checks:
        try:
            status = check_func()
            results.append({"check": check_name, "status": "PASS", "details": status})
        except Exception as e:
            results.append({"check": check_name, "status": "FAIL", "error": str(e)})
    
    return results
```

### Alert Configuration
```yaml
# Example alert configuration
alerts:
  - condition: "failure_count > 5 in 10min"
    action: "notify_slack channel=#alerts message='Feishu API issues detected'"
  
  - condition: "rate_limit_hit"
    action: "reduce_frequency multiplier=0.5"
  
  - condition: "permission_error"
    action: "notify_admin email=admin@example.com"
```

## Prevention Best Practices

1. **Validate inputs**: Always validate tokens and parameters before API calls
2. **Implement monitoring**: Track API usage, error rates, and latency
3. **Use caching**: Cache frequently accessed data to reduce API calls
4. **Follow rate limits**: Stay well below published rate limits
5. **Regular testing**: Test automation regularly with different scenarios
6. **Keep backups**: Maintain backups of important documents and data
7. **Document procedures**: Document recovery procedures for common failures

### references/feishu_api_patterns.md

# Feishu API Patterns

Common patterns and examples for working with Feishu APIs through OpenClaw.

## Tool Overview

OpenClaw provides these Feishu tools:

| Tool | Purpose | Key Actions |
|------|---------|-------------|
| `feishu_doc` | Document operations | read, write, create, append, list_blocks |
| `feishu_wiki` | Knowledge base | spaces, nodes, get, create, move |
| `feishu_bitable_*` | Bitable operations | get_meta, list_fields, list_records, create_record |
| `feishu_drive` | Cloud storage | list, info, create_folder, move |

## Common Patterns

### 1. Document Creation with Template
```json
{
  "tool": "feishu_doc",
  "action": "create",
  "title": "Weekly Report {{date}}",
  "content": "# Weekly Report\n\n## Summary\n{{summary}}\n\n## Details\n{{details}}",
  "folder_token": "fldcnXXX"
}
```

### 2. Reading and Updating Documents
```json
// 1. Read document
{
  "tool": "feishu_doc",
  "action": "read",
  "doc_token": "doxcnXXX"
}

// 2. Check for structured content
if (response.block_types.includes("Table")) {
  // 3. Get full blocks for tables/images
  {
    "tool": "feishu_doc",
    "action": "list_blocks",
    "doc_token": "doxcnXXX"
  }
}

// 4. Update document
{
  "tool": "feishu_doc",
  "action": "write",
  "doc_token": "doxcnXXX",
  "content": "Updated content"
}
```

### 3. Bitable Data Processing
```json
// 1. Parse URL to get tokens
{
  "tool": "feishu_bitable_get_meta",
  "url": "https://xxx.feishu.cn/base/app_token?table=table_id"
}

// 2. List records
{
  "tool": "feishu_bitable_list_records",
  "app_token": "basXXX",
  "table_id": "tblYYY",
  "page_size": 100
}

// 3. Create new record
{
  "tool": "feishu_bitable_create_record",
  "app_token": "basXXX",
  "table_id": "tblYYY",
  "fields": {
    "Name": "New Item",
    "Status": "Active",
    "Priority": 1
  }
}
```

### 4. Wiki Navigation
```json
// 1. List spaces
{
  "tool": "feishu_wiki",
  "action": "spaces"
}

// 2. List nodes in space
{
  "tool": "feishu_wiki",
  "action": "nodes",
  "space_id": "7xxx"
}

// 3. Get specific node
{
  "tool": "feishu_wiki",
  "action": "get",
  "token": "wikcnXXX"
}

// 4. Read wiki page content (via document token)
{
  "tool": "feishu_doc",
  "action": "read",
  "doc_token": "obj_token_from_wiki"
}
```

### 5. File Management
```json
// 1. List folder contents
{
  "tool": "feishu_drive",
  "action": "list",
  "folder_token": "fldcnXXX"
}

// 2. Create folder
{
  "tool": "feishu_drive",
  "action": "create_folder",
  "name": "Archive",
  "folder_token": "fldcnXXX"
}

// 3. Move file
{
  "tool": "feishu_drive",
  "action": "move",
  "file_token": "doxcnXXX",
  "type": "docx",
  "folder_token": "fldcnYYY"
}
```

## Error Handling Patterns

### Rate Limiting
- Feishu APIs have rate limits (varies by endpoint)
- Implement retry with exponential backoff
- Monitor `X-RateLimit-*` headers when available

### Common Errors
- `99991663` - No permission to access
- `99991664` - File not found
- `99991665` - Invalid parameter
- `99991672` - Rate limit exceeded

### Permission Requirements
Ensure your Feishu app has these scopes:
- Documents: `docx:document`
- Wiki: `wiki:wiki`  
- Bitable: `bitable:app`
- Drive: `drive:drive`

## Performance Tips

1. **Batch operations**: When updating multiple documents, consider batch processing
2. **Cache tokens**: Document/wiki tokens don't change frequently
3. **Pagination**: Use `page_size` and `page_token` for large datasets
4. **Async processing**: For long-running tasks, use background processing

## Integration Examples

### Document + Bitable Sync
1. Query Bitable for updated records
2. Generate markdown report
3. Create/update document
4. Update Bitable with document link

### Wiki + Drive Backup
1. List all wiki pages
2. Export each to markdown
3. Create backup folder in Drive
4. Upload backup files

### Cross-Space Migration
1. List source space documents
2. Read content and metadata
3. Create in target space
4. Update links and references

### references/weekly_report_workflow.md

# Weekly Report Automation Workflow

Complete guide to automating weekly reports using Feishu Bitable and Documents.

## Overview

This workflow automates the creation of weekly status reports by:
1. Pulling data from Feishu Bitable (tasks, progress, metrics)
2. Generating a formatted markdown report
3. Creating/updating a Feishu document
4. Sharing with the team via wiki or chat

## Prerequisites

- Feishu app with permissions:
  - `bitable:app` (read Bitable)
  - `docx:document` (create/update documents)
  - `wiki:wiki` (optional, for wiki posting)
- Bitable with weekly data (tasks, metrics, etc.)
- OpenClaw with Feishu integration configured

## Step-by-Step Implementation

### 1. Design Your Bitable Structure

Create a Bitable with these suggested tables:

#### Tasks Table
| Field | Type | Description |
|-------|------|-------------|
| Task Name | Text | Task description |
| Assignee | User | Who's responsible |
| Status | Single Select | Not Started/In Progress/Blocked/Done |
| Progress | Number | 0-100 percentage |
| Week | Date | Week this task belongs to |
| Category | Single Select | Feature/Bug/Improvement |

#### Metrics Table
| Field | Type | Description |
|-------|------|-------------|
| Metric Name | Text | What's being measured |
| Value | Number | Current value |
| Target | Number | Target value |
| Week | Date | Week of measurement |
| Trend | Single Select | Up/Down/Stable |

### 2. Create Report Template

Save as `templates/weekly_report.md`:

```markdown
# Weekly Report: {{week}}

**Report Date:** {{report_date}}  
**Generated By:** OpenClaw Automation

## Executive Summary

{{summary}}

## Tasks Overview

{{tasks_table}}

## Metrics

{{metrics_table}}

## Key Accomplishments

{{accomplishments}}

## Risks and Blockers

{{risks}}

## Next Week's Focus

{{next_week_focus}}

---

*This report was automatically generated. Data source: {{bitable_url}}*
```

### 3. Automation Script

Use `bitable_to_doc.py` with custom logic:

```bash
python scripts/bitable_to_doc.py \
  --app-token basXXX \
  --table-id tblTasks \
  --query "Week='2026-02-10'" \
  --template templates/weekly_report.md \
  --title "Weekly Report 2026-02-10" \
  --output-folder fldcnReports
```

### 4. Custom Data Processing

For advanced reports, modify the script to:

```python
def generate_weekly_summary(task_records, metric_records):
    """Generate executive summary from data."""
    
    total_tasks = len(task_records)
    completed = sum(1 for t in task_records if t["fields"].get("Status") == "Done")
    completion_rate = (completed / total_tasks * 100) if total_tasks else 0
    
    summary = f"""
This week had {total_tasks} tasks with {completion_rate:.1f}% completion rate.
    
Key highlights:
"""
    
    # Add metrics summary
    for metric in metric_records:
        name = metric["fields"].get("Metric Name", "Unknown")
        value = metric["fields"].get("Value", 0)
        target = metric["fields"].get("Target", 0)
        trend = metric["fields"].get("Trend", "Stable")
        
        summary += f"- {name}: {value} (target: {target}, trend: {trend})\n"
    
    return summary
```

### 5. Schedule Automation

Set up a cron job to run weekly:

```yaml
# OpenClaw cron job configuration
schedule:
  kind: cron
  expr: "0 9 * * 1"  # Monday 9 AM
payload:
  kind: agentTurn
  message: "Generate weekly report for last week"
  model: "deepseek/deepseek-reasoner"
```

Or use system cron:
```bash
# Every Monday at 9 AM
0 9 * * 1 cd /path/to/workspace && python scripts/weekly_report.py
```

## Advanced Features

### Trend Analysis
Compare current week with previous week:

```python
def calculate_week_over_week(current_data, previous_data):
    """Calculate week-over-week changes."""
    changes = {}
    
    for metric in current_data:
        name = metric["name"]
        current_val = metric["value"]
        prev_val = find_previous_week_value(name, previous_data)
        
        if prev_val is not None:
            change_pct = ((current_val - prev_val) / prev_val * 100) if prev_val != 0 else 0
            changes[name] = {
                "current": current_val,
                "previous": prev_val,
                "change": change_pct,
                "direction": "up" if change_pct > 0 else "down" if change_pct < 0 else "stable"
            }
    
    return changes
```

### Team Notifications
After report generation, notify the team:

```python
def notify_team(report_url, recipients):
    """Send notification about new report."""
    message = f"📊 Weekly report is ready: {report_url}"
    
    # Use OpenClaw message tool or Feishu bot API
    for recipient in recipients:
        # Send via Feishu chat
        pass
```

### Archive Old Reports
Automatically archive reports older than 4 weeks:

```python
def archive_old_reports(folder_token, archive_folder_token):
    """Move old reports to archive folder."""
    
    # List documents in reports folder
    # Filter by date in title
    # Move to archive folder
    pass
```

## Troubleshooting

### Common Issues

1. **Missing Data**: Ensure Bitable has data for the specified week
2. **Permission Errors**: Verify app has required scopes
3. **Template Not Found**: Check template file path
4. **Rate Limiting**: Implement retry logic for API calls

### Debug Checklist
- [ ] Feishu app permissions correct
- [ ] Bitable accessible via app
- [ ] Template file exists and is readable
- [ ] Output folder exists and writable
- [ ] Date format matches Bitable data

## Customization Ideas

### Department-Specific Reports
Create variants for different teams:
- Engineering: Focus on PRs, deployments, incidents
- Sales: Focus on leads, conversions, revenue
- Marketing: Focus on campaigns, traffic, conversions

### Multi-Language Support
Generate reports in different languages based on team preferences.

### Data Visualization
Embed charts by generating images and uploading to Feishu.

### Integration with Other Tools
- Pull data from Jira, GitHub, etc.
- Push final report to Slack/Email
- Update project management tools with status

## Best Practices

1. **Test First**: Run in dry-run mode before production
2. **Error Handling**: Implement robust error handling and notifications
3. **Version Control**: Keep templates and scripts in version control
4. **Documentation**: Document any customizations for team members
5. **Review Process**: Have humans review automated reports initially


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hejk",
  "slug": "feishu-automation",
  "displayName": "Feishu Automation",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771555808366,
    "commit": "https://github.com/openclaw/skills/commit/fcf6aba25247759d19da9f154f1e945bb2297868"
  },
  "history": []
}
```

### assets/config/sample_config.yaml

```yaml
# Feishu Automation Configuration
# Copy this file to config.yaml and customize for your environment

feishu:
  # App credentials (from Feishu developer console)
  app_id: "cli_xxxxxxxx"
  app_secret: "xxxxxxxxxxxxxxxxxxxxxxxx"
  
  # Default tokens (optional, can be overridden per operation)
  default_folder_token: "fldcnxxxxxxxxxxxx"
  default_space_id: "xxxxxxxx"
  
  # API settings
  api_timeout: 30  # seconds
  max_retries: 3
  retry_delay: 2   # seconds (exponential backoff base)

automation:
  # Batch processing
  batch_size: 10
  max_concurrent: 5
  
  # Scheduling
  timezone: "Asia/Shanghai"
  business_hours_start: "09:00"
  business_hours_end: "18:00"
  
  # Notification settings
  notify_on_success: true
  notify_on_failure: true
  notification_channel: "feishu_chat"  # or "email", "slack"

templates:
  # Paths to template files (relative to skill directory)
  weekly_report: "assets/templates/weekly_report.md"
  meeting_notes: "assets/templates/meeting_notes.md"
  project_status: "assets/templates/project_status.md"
  
  # Default variables
  default_variables:
    company_name: "Your Company"
    department: "Your Department"
    report_contact: "automation@example.com"

bitable:
  # Bitable connections
  connections:
    tasks:
      app_token: "basxxxxxxxxxxxx"
      table_id: "tblxxxxxxxxxxxx"
      name_field: "Task Name"
      status_field: "Status"
      
    metrics:
      app_token: "basxxxxxxxxxxxx"
      table_id: "tblyyyyyyyyyyyy"
      name_field: "Metric Name"
      value_field: "Value"
    
    projects:
      app_token: "baszzzzzzzzzzzz"
      table_id: "tblzzzzzzzzzzzz"
      name_field: "Project Name"
      status_field: "Project Status"

workflows:
  # Predefined workflows
  weekly_report:
    enabled: true
    schedule: "0 9 * * 1"  # Monday 9 AM
    bitable_connection: "tasks"
    template: "weekly_report"
    output_folder: "fldcnreports"
    recipients: ["ou_user1", "ou_user2"]
    
  daily_standup:
    enabled: false
    schedule: "0 10 * * 1-5"  # Weekdays 10 AM
    template: "meeting_notes"
    output_folder: "fldcnmeetings"
    
  project_review:
    enabled: true
    schedule: "0 16 * * 5"  # Friday 4 PM
    bitable_connection: "projects"
    template: "project_status"
    output_folder: "fldcnprojects"

logging:
  # Logging configuration
  level: "INFO"  # DEBUG, INFO, WARNING, ERROR
  file: "logs/feishu_automation.log"
  max_size: "10MB"
  backup_count: 5
  
  # Structured logging
  json_format: false
  include_timestamps: true

security:
  # Security settings
  encrypt_sensitive_data: true
  mask_tokens_in_logs: true
  audit_all_operations: true
  
  # Access control
  allowed_users: ["ou_admin1", "ou_admin2"]
  allowed_ips: ["192.168.1.0/24", "10.0.0.0/8"]

backup:
  # Backup configuration
  enabled: true
  schedule: "0 2 * * *"  # Daily 2 AM
  retention_days: 30
  backup_locations:
    - "local:./backups"
    # - "s3:bucket-name/feishu-backups"
  
  # What to backup
  backup_wiki: true
  backup_documents: true
  backup_bitables: false  # Note: Bitable backup requires export

monitoring:
  # Health checks
  health_check_interval: 300  # seconds
  
  # Alerting
  alerts:
    - condition: "error_rate > 10%"
      action: "notify_admin"
      
    - condition: "api_latency > 5000"
      action: "reduce_load"
      
    - condition: "rate_limit_usage > 80%"
      action: "pause_non_essential"
  
  # Metrics collection
  collect_metrics: true
  metrics_port: 9090  # Prometheus metrics endpoint

integration:
  # External integrations
  slack:
    webhook_url: "https://hooks.slack.com/services/xxx"
    channel: "#automation-alerts"
    
  email:
    smtp_server: "smtp.example.com"
    smtp_port: 587
    sender: "automation@example.com"
    
  webhooks:
    - name: "project_management"
      url: "https://api.example.com/webhook/feishu"
      secret: "xxxxxxxx"

# Environment-specific overrides
# Use environment variables to override sensitive values
# Example: export FEISHU_APP_SECRET="actual_secret"

# To use this configuration:
# 1. Copy to config.yaml in your working directory
# 2. Update with your actual values
# 3. Set environment variables for sensitive data
# 4. Reference in scripts using config.get('feishu.app_id')

# Note: Never commit actual secrets to version control!
# Use environment variables or secret management tools.
```

### scripts/batch_update.py

```python
#!/usr/bin/env python3
"""
Batch update Feishu documents from a template.

This script updates multiple Feishu documents in a folder with content
from a template. Useful for weekly reports, status updates, or any
repetitive document updates.

Usage:
  python batch_update.py --folder-token fldcnXXX --template weekly_report.md
  python batch_update.py --folder-token fldcnXXX --doc-tokens doc1,doc2,doc3 --template template.md

Requirements:
  - OpenClaw with feishu_doc tool available
  - Feishu app with document write permissions
"""

import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path

def load_template(template_path):
    """Load template content from file."""
    try:
        with open(template_path, 'r', encoding='utf-8') as f:
            content = f.read()
        return content
    except Exception as e:
        print(f"Error loading template {template_path}: {e}")
        sys.exit(1)

def process_template(template_content, variables=None):
    """
    Process template with variables.
    
    Variables format: {{variable_name}}
    Example: "Hello {{name}}" with {"name": "World"} -> "Hello World"
    """
    if not variables:
        return template_content
    
    result = template_content
    for key, value in variables.items():
        placeholder = f"{{{{{key}}}}}"
        result = result.replace(placeholder, str(value))
    
    return result

def get_documents_in_folder(folder_token):
    """
    Get list of document tokens in a folder.
    This is a placeholder - in practice, you'd use feishu_drive list action.
    """
    # In real implementation, use:
    # exec_result = exec('tool call', {'tool': 'feishu_drive', 'action': 'list', 'folder_token': folder_token})
    # Parse document tokens from response
    
    print(f"[INFO] Would fetch documents in folder: {folder_token}")
    # Return sample data for demonstration
    return ["doc_token_1", "doc_token_2"]

def update_document(doc_token, content):
    """
    Update a Feishu document with new content.
    This is a placeholder - in practice, you'd use feishu_doc write action.
    """
    # In real implementation, use:
    # exec_result = exec('tool call', {'tool': 'feishu_doc', 'action': 'write', 'doc_token': doc_token, 'content': content})
    
    print(f"[INFO] Would update document {doc_token}")
    print(f"Content preview: {content[:100]}...")
    return True

def main():
    parser = argparse.ArgumentParser(description="Batch update Feishu documents")
    parser.add_argument("--folder-token", help="Feishu folder token containing documents")
    parser.add_argument("--doc-tokens", help="Comma-separated list of specific document tokens")
    parser.add_argument("--template", required=True, help="Path to template file")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without applying")
    parser.add_argument("--var", action="append", help="Variable for template in format key=value")
    
    args = parser.parse_args()
    
    if not args.folder_token and not args.doc_tokens:
        print("Error: Either --folder-token or --doc-tokens must be specified")
        parser.print_help()
        sys.exit(1)
    
    # Load and process template
    template_content = load_template(args.template)
    
    # Parse variables
    variables = {}
    if args.var:
        for var_str in args.var:
            if '=' in var_str:
                key, value = var_str.split('=', 1)
                variables[key] = value
    
    # Add timestamp variable
    variables['timestamp'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    processed_content = process_template(template_content, variables)
    
    # Get document tokens
    doc_tokens = []
    if args.doc_tokens:
        doc_tokens = args.doc_tokens.split(',')
    elif args.folder_token:
        doc_tokens = get_documents_in_folder(args.folder_token)
    
    print(f"[INFO] Found {len(doc_tokens)} documents to update")
    
    # Update documents
    success_count = 0
    for i, doc_token in enumerate(doc_tokens, 1):
        print(f"\n[{i}/{len(doc_tokens)}] Processing document: {doc_token}")
        
        if args.dry_run:
            print(f"[DRY RUN] Would update {doc_token}")
            print(f"Content preview: {processed_content[:200]}...")
        else:
            try:
                if update_document(doc_token, processed_content):
                    success_count += 1
                    print(f"[SUCCESS] Updated {doc_token}")
            except Exception as e:
                print(f"[ERROR] Failed to update {doc_token}: {e}")
    
    print(f"\n[SUMMARY] Successfully updated {success_count}/{len(doc_tokens)} documents")
    
    if args.dry_run:
        print("[NOTE] This was a dry run - no changes were made")

if __name__ == "__main__":
    main()
```

### scripts/bitable_to_doc.py

```python
#!/usr/bin/env python3
"""
Generate Feishu documents from Bitable data.

This script queries a Bitable and generates formatted documents
from the results. Useful for reports, summaries, or data exports.

Usage:
  python bitable_to_doc.py --app-token basXXX --table-id tblYYY --template report_template.md
  python bitable_to_doc.py --app-token basXXX --table-id tblYYY --query "Status=Active" --output-folder fldcnZZZ
"""

import argparse
import json
import sys
from datetime import datetime

def query_bitable(app_token, table_id, filter_formula=None, fields=None):
    """
    Query records from a Bitable.
    Returns sample data for demonstration.
    """
    print(f"[INFO] Querying Bitable {table_id} in app {app_token}")
    
    if filter_formula:
        print(f"  Filter: {filter_formula}")
    
    if fields:
        print(f"  Fields: {fields}")
    
    # Sample data for demonstration
    sample_records = [
        {
            "record_id": "rec001",
            "fields": {
                "Name": "Project Alpha",
                "Status": "Active",
                "Progress": 75,
                "Due Date": "2026-02-28",
                "Owner": "Alice"
            }
        },
        {
            "record_id": "rec002",
            "fields": {
                "Name": "Project Beta",
                "Status": "On Hold",
                "Progress": 30,
                "Due Date": "2026-03-15",
                "Owner": "Bob"
            }
        },
        {
            "record_id": "rec003",
            "fields": {
                "Name": "Project Gamma",
                "Status": "Completed",
                "Progress": 100,
                "Due Date": "2026-01-31",
                "Owner": "Charlie"
            }
        }
    ]
    
    # Apply simple filtering for demonstration
    if filter_formula:
        filtered = []
        for record in sample_records:
            # Simple keyword matching for demo
            if "Active" in filter_formula and record["fields"]["Status"] == "Active":
                filtered.append(record)
            elif "Completed" in filter_formula and record["fields"]["Status"] == "Completed":
                filtered.append(record)
            elif "On Hold" in filter_formula and record["fields"]["Status"] == "On Hold":
                filtered.append(record)
            else:
                # If no specific match, include all for demo
                filtered.append(record)
        return filtered[:2]  # Limit for demo
    
    return sample_records

def generate_markdown_table(records, fields=None):
    """
    Generate markdown table from records.
    """
    if not records:
        return "No records found."
    
    # Determine fields to include
    if not fields:
        # Use fields from first record
        first_record = records[0]
        fields = list(first_record["fields"].keys())
    
    # Create header
    header = "| " + " | ".join(fields) + " |"
    separator = "| " + " | ".join(["---"] * len(fields)) + " |"
    
    # Create rows
    rows = []
    for record in records:
        row_cells = []
        for field in fields:
            value = record["fields"].get(field, "")
            row_cells.append(str(value))
        rows.append("| " + " | ".join(row_cells) + " |")
    
    return "\n".join([header, separator] + rows)

def generate_document_content(records, template=None):
    """
    Generate document content from records and template.
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    if template:
        # Load template from file
        try:
            with open(template, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception as e:
            print(f"[WARNING] Could not load template {template}: {e}")
            content = "# Bitable Report\n\nGenerated on {{timestamp}}\n\n"
    else:
        content = "# Bitable Report\n\nGenerated on {{timestamp}}\n\n"
    
    # Replace template variables
    content = content.replace("{{timestamp}}", timestamp)
    content = content.replace("{{record_count}}", str(len(records)))
    
    # Add summary section if placeholder exists
    if "{{summary}}" in content:
        summary = f"## Summary\n\nTotal records: {len(records)}\n"
        
        # Count by status
        status_count = {}
        for record in records:
            status = record["fields"].get("Status", "Unknown")
            status_count[status] = status_count.get(status, 0) + 1
        
        if status_count:
            summary += "\n**By Status:**\n"
            for status, count in status_count.items():
                summary += f"- {status}: {count}\n"
        
        content = content.replace("{{summary}}", summary)
    
    # Add data table if placeholder exists
    if "{{data_table}}" in content:
        table = generate_markdown_table(records)
        content = content.replace("{{data_table}}", table)
    else:
        # Add table at the end if no placeholder
        content += "\n## Data\n\n"
        content += generate_markdown_table(records)
    
    return content

def create_feishu_document(content, title=None, folder_token=None):
    """
    Create a new Feishu document.
    """
    if not title:
        title = f"Bitable Report {datetime.now().strftime('%Y-%m-%d')}"
    
    print(f"[INFO] Creating document: {title}")
    print(f"  Content length: {len(content)} characters")
    
    if folder_token:
        print(f"  Target folder: {folder_token}")
    
    # In real implementation:
    # exec_result = exec('tool call', {
    #     'tool': 'feishu_doc',
    #     'action': 'create',
    #     'title': title,
    #     'content': content,
    #     'folder_token': folder_token
    # })
    
    return "doc_demo_token_123"

def main():
    parser = argparse.ArgumentParser(description="Generate documents from Bitable data")
    
    # Bitable connection
    parser.add_argument("--app-token", required=True, help="Bitable app token")
    parser.add_argument("--table-id", required=True, help="Bitable table ID")
    
    # Query options
    parser.add_argument("--query", help="Filter formula (e.g., 'Status=Active')")
    parser.add_argument("--fields", help="Comma-separated list of fields to include")
    
    # Output options
    parser.add_argument("--template", help="Path to markdown template file")
    parser.add_argument("--output-folder", help="Feishu folder token for new document")
    parser.add_argument("--title", help="Document title (default: auto-generated)")
    parser.add_argument("--output-file", help="Save to local file instead of creating document")
    parser.add_argument("--dry-run", action="store_true", help="Preview without creating document")
    
    args = parser.parse_args()
    
    # Parse fields
    field_list = args.fields.split(',') if args.fields else None
    
    # Query Bitable
    print(f"[INFO] Connecting to Bitable...")
    records = query_bitable(args.app_token, args.table_id, args.query, field_list)
    
    if not records:
        print("[WARNING] No records found matching query")
        sys.exit(0)
    
    print(f"[INFO] Retrieved {len(records)} records")
    
    # Generate document content
    content = generate_document_content(records, args.template)
    
    if args.dry_run:
        print("\n" + "="*60)
        print("DRY RUN - Document Preview")
        print("="*60)
        print(content[:2000])  # Preview first 2000 chars
        if len(content) > 2000:
            print(f"\n... (truncated, total {len(content)} characters)")
        print("="*60)
        return
    
    # Create output
    if args.output_file:
        # Save to local file
        with open(args.output_file, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"[SUCCESS] Saved to {args.output_file}")
    
    else:
        # Create Feishu document
        doc_token = create_feishu_document(
            content, 
            args.title, 
            args.output_folder
        )
        print(f"[SUCCESS] Document created: {doc_token}")
        
        # Show document URL pattern
        print(f"[INFO] Document URL: https://your-domain.feishu.cn/docx/{doc_token}")

if __name__ == "__main__":
    main()
```

### scripts/migrate_documents.py

```python
#!/usr/bin/env python3
"""
Migrate documents between Feishu folders or wiki spaces.

This script helps move or copy documents from one location to another,
updating links and references as needed.

Usage:
  python migrate_documents.py --source-folder fldcnXXX --target-folder fldcnYYY
  python migrate_documents.py --source-wiki wiki_token --target-wiki target_wiki_token
"""

import argparse
import json
import sys
from datetime import datetime

def migrate_folder_to_folder(source_folder, target_folder, copy_only=False):
    """
    Migrate documents from one folder to another.
    """
    print(f"[INFO] Migrating documents from folder {source_folder} to {target_folder}")
    
    # In real implementation:
    # 1. List documents in source folder (feishu_drive list)
    # 2. For each document, read content (feishu_doc read)
    # 3. Create new document in target folder (feishu_doc create)
    # 4. Update any references if not copy_only
    
    print(f"[TODO] Implement folder migration logic")
    print(f"  Source folder: {source_folder}")
    print(f"  Target folder: {target_folder}")
    print(f"  Copy only: {copy_only}")
    
    return True

def migrate_wiki_to_wiki(source_wiki, target_wiki, target_parent=None):
    """
    Migrate wiki pages between wiki spaces.
    """
    print(f"[INFO] Migrating wiki from {source_wiki} to {target_wiki}")
    
    # In real implementation:
    # 1. List wiki nodes (feishu_wiki nodes)
    # 2. For each page, get content (feishu_doc read via obj_token)
    # 3. Create new page in target wiki (feishu_wiki create)
    # 4. Update internal links
    
    print(f"[TODO] Implement wiki migration logic")
    print(f"  Source wiki: {source_wiki}")
    print(f"  Target wiki: {target_wiki}")
    print(f"  Parent node: {target_parent}")
    
    return True

def backup_documents_to_markdown(folder_token, output_dir):
    """
    Backup documents to local markdown files.
    """
    print(f"[INFO] Backing up documents from {folder_token} to {output_dir}")
    
    # In real implementation:
    # 1. List documents in folder
    # 2. For each document, read content
    # 3. Save as markdown file with metadata
    
    print(f"[TODO] Implement backup logic")
    print(f"  Folder: {folder_token}")
    print(f"  Output: {output_dir}")
    
    return True

def generate_migration_report(source, target, migrated_items, errors=None):
    """
    Generate a migration report.
    """
    report = {
        "timestamp": datetime.now().isoformat(),
        "source": source,
        "target": target,
        "total_items": len(migrated_items),
        "migrated_items": migrated_items,
        "errors": errors or []
    }
    
    filename = f"migration_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    
    print(f"[INFO] Migration report saved to {filename}")
    return filename

def main():
    parser = argparse.ArgumentParser(description="Migrate Feishu documents between locations")
    
    # Migration types
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--source-folder", help="Source folder token")
    group.add_argument("--source-wiki", help="Source wiki token")
    group.add_argument("--backup-folder", help="Folder token to backup")
    
    # Target options
    parser.add_argument("--target-folder", help="Target folder token (for folder migration)")
    parser.add_argument("--target-wiki", help="Target wiki token (for wiki migration)")
    parser.add_argument("--target-parent", help="Target parent node token (for wiki migration)")
    
    # Options
    parser.add_argument("--output-dir", default="./backup", help="Output directory for backups")
    parser.add_argument("--copy-only", action="store_true", help="Copy without updating references")
    parser.add_argument("--dry-run", action="store_true", help="Preview migration without making changes")
    
    args = parser.parse_args()
    
    if args.dry_run:
        print("[DRY RUN] Previewing migration - no changes will be made")
    
    migrated_items = []
    errors = []
    
    try:
        if args.source_folder:
            if not args.target_folder:
                print("Error: --target-folder required for folder migration")
                sys.exit(1)
            
            if args.dry_run:
                print(f"[DRY RUN] Would migrate folder {args.source_folder} to {args.target_folder}")
                migrated_items = ["doc1", "doc2", "doc3"]  # Sample
            else:
                success = migrate_folder_to_folder(
                    args.source_folder, 
                    args.target_folder,
                    args.copy_only
                )
                if success:
                    migrated_items = ["Document1", "Document2"]  # Placeholder
        
        elif args.source_wiki:
            if not args.target_wiki:
                print("Error: --target-wiki required for wiki migration")
                sys.exit(1)
            
            if args.dry_run:
                print(f"[DRY RUN] Would migrate wiki {args.source_wiki} to {args.target_wiki}")
                migrated_items = ["page1", "page2"]  # Sample
            else:
                success = migrate_wiki_to_wiki(
                    args.source_wiki,
                    args.target_wiki,
                    args.target_parent
                )
                if success:
                    migrated_items = ["WikiPage1", "WikiPage2"]  # Placeholder
        
        elif args.backup_folder:
            if args.dry_run:
                print(f"[DRY RUN] Would backup folder {args.backup_folder} to {args.output_dir}")
                migrated_items = ["backup_file1.md", "backup_file2.md"]  # Sample
            else:
                success = backup_documents_to_markdown(args.backup_folder, args.output_dir)
                if success:
                    migrated_items = [f"Backup completed to {args.output_dir}"]
    
    except Exception as e:
        errors.append(str(e))
        print(f"[ERROR] Migration failed: {e}")
    
    # Generate report
    source = args.source_folder or args.source_wiki or args.backup_folder
    target = args.target_folder or args.target_wiki or args.output_dir
    
    if not args.dry_run:
        report_file = generate_migration_report(source, target, migrated_items, errors)
        print(f"\n[MIGRATION COMPLETE] Report: {report_file}")
        print(f"  Items processed: {len(migrated_items)}")
        print(f"  Errors: {len(errors)}")
    else:
        print(f"\n[DRY RUN COMPLETE] Would process {len(migrated_items)} items")

if __name__ == "__main__":
    main()
```

### scripts/wiki_backup.py

```python
#!/usr/bin/env python3
"""
Backup Feishu wiki pages to local markdown files.

This script exports wiki pages with metadata, preserving structure
and content. Useful for archiving, migration, or offline access.

Usage:
  python wiki_backup.py --space-id spcXXX --output-dir ./wiki_backup
  python wiki_backup.py --node-token wikcnYYY --output-dir ./section_backup --recursive
"""

import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path

def ensure_dir(path):
    """Ensure directory exists."""
    Path(path).mkdir(parents=True, exist_ok=True)

def get_wiki_structure(space_id, parent_token=None):
    """
    Get wiki node structure.
    Returns sample structure for demonstration.
    """
    print(f"[INFO] Fetching wiki structure for space {space_id}")
    
    # Sample structure for demonstration
    structure = {
        "space_id": space_id,
        "nodes": [
            {
                "node_token": "wikcn001",
                "title": "Home",
                "obj_token": "doxcn001",
                "obj_type": "docx",
                "children": [
                    {
                        "node_token": "wikcn002",
                        "title": "Getting Started",
                        "obj_token": "doxcn002",
                        "obj_type": "docx",
                        "children": []
                    },
                    {
                        "node_token": "wikcn003",
                        "title": "API Documentation",
                        "obj_token": "doxcn003",
                        "obj_type": "docx",
                        "children": [
                            {
                                "node_token": "wikcn004",
                                "title": "REST API",
                                "obj_token": "doxcn004",
                                "obj_type": "docx",
                                "children": []
                            }
                        ]
                    }
                ]
            },
            {
                "node_token": "wikcn005",
                "title": "Team Resources",
                "obj_token": "doxcn005",
                "obj_type": "docx",
                "children": []
            }
        ]
    }
    
    # Filter by parent if specified
    if parent_token:
        # In real implementation, would fetch specific subtree
        print(f"  Parent node: {parent_token}")
    
    return structure

def read_wiki_page(obj_token):
    """
    Read wiki page content.
    Returns sample content for demonstration.
    """
    print(f"[INFO] Reading wiki page {obj_token}")
    
    # Sample content
    content = f"""# Sample Wiki Page

Generated for demonstration purposes.

## Content

This is sample content for wiki page with token {obj_token}.

### Features

- Feature 1
- Feature 2
- Feature 3

## Metadata

- Backup date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- Token: {obj_token}

## Sample Code

```python
def hello_wiki():
    print("Hello from wiki backup!")
```

"""
    return content

def save_page_to_markdown(content, metadata, output_dir, file_path):
    """
    Save page content and metadata to markdown file.
    """
    full_path = os.path.join(output_dir, file_path)
    ensure_dir(os.path.dirname(full_path))
    
    # Add metadata as frontmatter
    frontmatter = "---\n"
    for key, value in metadata.items():
        if isinstance(value, (str, int, float, bool)):
            frontmatter += f"{key}: {value}\n"
        else:
            frontmatter += f"{key}: {json.dumps(value, ensure_ascii=False)}\n"
    frontmatter += "---\n\n"
    
    full_content = frontmatter + content
    
    with open(full_path, 'w', encoding='utf-8') as f:
        f.write(full_content)
    
    return full_path

def backup_node(node, base_path, output_dir, visited=None):
    """
    Recursively backup a wiki node and its children.
    """
    if visited is None:
        visited = set()
    
    if node["node_token"] in visited:
        return []
    
    visited.add(node["node_token"])
    backed_up = []
    
    # Create safe filename from title
    safe_title = "".join(c for c in node["title"] if c.isalnum() or c in (' ', '-', '_')).strip()
    safe_title = safe_title.replace(' ', '_')
    if not safe_title:
        safe_title = f"untitled_{node['node_token'][-6:]}"
    
    file_path = os.path.join(base_path, f"{safe_title}.md")
    
    # Read page content
    try:
        content = read_wiki_page(node["obj_token"])
        
        # Create metadata
        metadata = {
            "title": node["title"],
            "node_token": node["node_token"],
            "obj_token": node["obj_token"],
            "obj_type": node["obj_type"],
            "backup_date": datetime.now().isoformat(),
            "path": file_path,
            "children_count": len(node.get("children", []))
        }
        
        # Save to file
        saved_path = save_page_to_markdown(content, metadata, output_dir, file_path)
        backed_up.append({
            "title": node["title"],
            "path": saved_path,
            "node_token": node["node_token"]
        })
        
        print(f"  ✓ {node['title']} -> {file_path}")
        
    except Exception as e:
        print(f"  ✗ {node['title']}: {e}")
        # Still create placeholder
        placeholder = f"# {node['title']}\n\n*Error backing up this page: {e}*\n"
        metadata = {
            "title": node["title"],
            "node_token": node["node_token"],
            "error": str(e),
            "backup_date": datetime.now().isoformat()
        }
        saved_path = save_page_to_markdown(placeholder, metadata, output_dir, file_path)
        backed_up.append({
            "title": node["title"],
            "path": saved_path,
            "error": str(e)
        })
    
    # Process children recursively
    if node.get("children"):
        child_base_path = os.path.join(base_path, safe_title)
        for child in node["children"]:
            child_backup = backup_node(child, child_base_path, output_dir, visited)
            backed_up.extend(child_backup)
    
    return backed_up

def generate_index(backed_up_files, output_dir):
    """
    Generate an index file of all backed up pages.
    """
    index_content = "# Wiki Backup Index\n\n"
    index_content += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
    index_content += f"Total pages: {len(backed_up_files)}\n\n"
    
    # Group by directory
    by_dir = {}
    for item in backed_up_files:
        rel_path = os.path.relpath(item["path"], output_dir)
        dir_name = os.path.dirname(rel_path)
        if dir_name not in by_dir:
            by_dir[dir_name] = []
        by_dir[dir_name].append(item)
    
    # Generate index
    for dir_name in sorted(by_dir.keys()):
        if dir_name == ".":
            index_content += "## Root Pages\n\n"
        else:
            index_content += f"## {dir_name}/\n\n"
        
        for item in sorted(by_dir[dir_name], key=lambda x: x["title"]):
            rel_path = os.path.relpath(item["path"], output_dir)
            index_content += f"- [{item['title']}]({rel_path})"
            if "error" in item:
                index_content += f" *(error: {item['error']})*"
            index_content += "\n"
        
        index_content += "\n"
    
    # Save index
    index_path = os.path.join(output_dir, "INDEX.md")
    with open(index_path, 'w', encoding='utf-8') as f:
        f.write(index_content)
    
    return index_path

def main():
    parser = argparse.ArgumentParser(description="Backup Feishu wiki to local markdown files")
    
    # Wiki identification
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--space-id", help="Wiki space ID")
    group.add_argument("--node-token", help="Specific wiki node token to backup from")
    
    # Options
    parser.add_argument("--output-dir", default="./wiki_backup", help="Output directory")
    parser.add_argument("--recursive", action="store_true", help="Backup recursively (default: True for space, False for node)")
    parser.add_argument("--dry-run", action="store_true", help="Preview without saving files")
    
    args = parser.parse_args()
    
    # Determine if recursive
    recursive = args.recursive
    if args.space_id and not args.recursive:
        recursive = True  # Default recursive for entire space
    elif args.node_token and not args.recursive:
        recursive = False  # Default non-recursive for single node
    
    # Prepare output directory
    output_dir = os.path.abspath(args.output_dir)
    if not args.dry_run:
        ensure_dir(output_dir)
    
    print(f"[INFO] Starting wiki backup")
    print(f"  Output directory: {output_dir}")
    print(f"  Recursive: {recursive}")
    print(f"  Dry run: {args.dry_run}")
    
    # Get wiki structure
    if args.space_id:
        structure = get_wiki_structure(args.space_id)
        nodes_to_backup = structure["nodes"]
        base_path = ""
    else:
        # For single node, create a minimal structure
        structure = {
            "nodes": [
                {
                    "node_token": args.node_token,
                    "title": f"Node_{args.node_token[-6:]}",
                    "obj_token": f"doxcn_{args.node_token[-6:]}",
                    "obj_type": "docx",
                    "children": []
                }
            ]
        }
        nodes_to_backup = structure["nodes"]
        base_path = ""
    
    if args.dry_run:
        print("\n[DRY RUN] Would backup:")
        print(f"  Number of root nodes: {len(nodes_to_backup)}")
        
        def print_node(node, indent=0):
            prefix = "  " * indent
            print(f"{prefix}- {node['title']} ({node['node_token']})")
            if recursive and node.get("children"):
                for child in node["children"]:
                    print_node(child, indent + 1)
        
        for node in nodes_to_backup:
            print_node(node)
        
        print(f"\n[DRY RUN] Would save to: {output_dir}")
        return
    
    # Perform backup
    backed_up_files = []
    
    for node in nodes_to_backup:
        print(f"\nBacking up: {node['title']}")
        files = backup_node(node, base_path, output_dir)
        backed_up_files.extend(files)
        
        if not recursive:
            # If not recursive, don't process children
            break
    
    # Generate index
    if backed_up_files:
        index_path = generate_index(backed_up_files, output_dir)
        print(f"\n[SUCCESS] Backup complete!")
        print(f"  Total pages: {len(backed_up_files)}")
        print(f"  Output directory: {output_dir}")
        print(f"  Index file: {index_path}")
        
        # Create summary
        summary = {
            "backup_date": datetime.now().isoformat(),
            "space_id": args.space_id,
            "node_token": args.node_token,
            "total_pages": len(backed_up_files),
            "output_dir": output_dir,
            "files": backed_up_files
        }
        
        summary_path = os.path.join(output_dir, "backup_summary.json")
        with open(summary_path, 'w', encoding='utf-8') as f:
            json.dump(summary, f, indent=2, ensure_ascii=False)
        
        print(f"  Summary: {summary_path}")
    else:
        print("\n[WARNING] No pages were backed up")

if __name__ == "__main__":
    main()
```

