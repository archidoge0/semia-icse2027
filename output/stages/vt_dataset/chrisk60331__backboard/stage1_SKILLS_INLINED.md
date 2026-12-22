---
name: backboard
description: Integrate Backboard.io for assistants, threads, memories, and document RAG via a local backend on http://localhost:5100.
---

## Tools

This skill connects to a local Flask backend that wraps the Backboard SDK. The backend must be running on `http://localhost:5100`.

### backboard_create_assistant

Create a new Backboard assistant with a name and system prompt.

**Parameters:**
- `name` (string, required): Name of the assistant
- `system_prompt` (string, required): System instructions for the assistant

**Example:**
```json
{
  "name": "Support Bot",
  "system_prompt": "You are a helpful customer support assistant."
}
```

### backboard_list_assistants

List all available Backboard assistants.

**Parameters:** None

### backboard_get_assistant

Get details of a specific assistant.

**Parameters:**
- `assistant_id` (string, required): ID of the assistant

### backboard_delete_assistant

Delete an assistant.

**Parameters:**
- `assistant_id` (string, required): ID of the assistant to delete

### backboard_create_thread

Create a new conversation thread for an assistant.

**Parameters:**
- `assistant_id` (string, required): ID of the assistant to create thread for

### backboard_list_threads

List all conversation threads, optionally filtered by assistant.

**Parameters:**
- `assistant_id` (string, optional): Filter threads by assistant ID

### backboard_get_thread

Get a thread with its message history.

**Parameters:**
- `thread_id` (string, required): ID of the thread

### backboard_send_message

Send a message to a thread and get a response.

**Parameters:**
- `thread_id` (string, required): ID of the thread
- `content` (string, required): Message content
- `memory` (string, optional): Memory mode - "Auto", "Readonly", or "off" (default: "Auto")

### backboard_add_memory

Store a memory for an assistant that persists across conversations.

**Parameters:**
- `assistant_id` (string, required): ID of the assistant
- `content` (string, required): Memory content to store
- `metadata` (object, optional): Additional metadata for the memory

**Example:**
```json
{
  "assistant_id": "asst_123",
  "content": "User prefers Python programming and dark mode interfaces",
  "metadata": {"category": "preferences"}
}
```

### backboard_list_memories

List all memories for an assistant.

**Parameters:**
- `assistant_id` (string, required): ID of the assistant

### backboard_get_memory

Get a specific memory.

**Parameters:**
- `assistant_id` (string, required): ID of the assistant
- `memory_id` (string, required): ID of the memory

### backboard_update_memory

Update an existing memory.

**Parameters:**
- `assistant_id` (string, required): ID of the assistant
- `memory_id` (string, required): ID of the memory
- `content` (string, required): New content for the memory

### backboard_delete_memory

Delete a memory.

**Parameters:**
- `assistant_id` (string, required): ID of the assistant
- `memory_id` (string, required): ID of the memory to delete

### backboard_memory_stats

Get memory statistics for an assistant.

**Parameters:**
- `assistant_id` (string, required): ID of the assistant

### backboard_upload_document

Upload a document to an assistant or thread for RAG (Retrieval-Augmented Generation).

**Parameters:**
- `assistant_id` (string, optional): ID of the assistant (use this OR thread_id)
- `thread_id` (string, optional): ID of the thread (use this OR assistant_id)
- `file_path` (string, required): Path to the document file

**Supported file types:** PDF, DOCX, XLSX, PPTX, TXT, CSV, MD, PY, JS, HTML, CSS, XML, JSON

### backboard_list_documents

List documents for an assistant or thread.

**Parameters:**
- `assistant_id` (string, optional): ID of the assistant
- `thread_id` (string, optional): ID of the thread

### backboard_document_status

Check the processing status of an uploaded document.

**Parameters:**
- `document_id` (string, required): ID of the document

### backboard_delete_document

Delete a document.

**Parameters:**
- `document_id` (string, required): ID of the document to delete

## Instructions

When the user asks about:

### Memory Operations
- "Remember that..." or "Store this..." → Use `backboard_add_memory`
- "What do you remember about..." → Use `backboard_list_memories` or `backboard_get_memory`
- "Forget..." or "Delete memory..." → Use `backboard_delete_memory`
- "Update my preference..." → Use `backboard_update_memory`

### Document Operations
- "Upload this document" or "Index this file" → Use `backboard_upload_document`
- "What documents do I have?" → Use `backboard_list_documents`
- "Is my document ready?" → Use `backboard_document_status`

### Assistant Management
- "Create a new assistant" → Use `backboard_create_assistant`
- "List my assistants" → Use `backboard_list_assistants`
- "Delete assistant" → Use `backboard_delete_assistant`

### Conversation Threading
- "Start a new conversation" → Use `backboard_create_thread`
- "Show conversation history" → Use `backboard_get_thread`
- "Send message to thread" → Use `backboard_send_message`

### General Guidelines
1. Always confirm successful operations with the user
2. When creating assistants, suggest meaningful names and system prompts
3. For document uploads, verify the file type is supported before attempting
4. When using memory, explain what information is being stored
5. Thread IDs and assistant IDs should be stored/tracked for the user's context

## Examples

### Example 1: Store a User Preference
- User: "Remember that I prefer dark mode and Python code examples"
- Action: Call `backboard_add_memory` with content "User prefers dark mode interfaces and Python code examples" and metadata `{"category": "preferences"}`
- Response: "I've stored your preferences. You prefer dark mode and Python code examples."

### Example 2: Create an Assistant
- User: "Create a code review assistant"
- Action: Call `backboard_create_assistant` with name "Code Reviewer" and system_prompt "You are an expert code reviewer. Analyze code for bugs, performance issues, and best practices. Provide constructive feedback."
- Response: "Created your Code Reviewer assistant (ID: asst_xxx). It's ready to review code and provide feedback."

### Example 3: Upload and Query a Document
- User: "Upload my project documentation and then tell me what it covers"
- Action 1: Call `backboard_upload_document` with the file
- Action 2: Wait for processing, check status with `backboard_document_status`
- Action 3: Use `backboard_send_message` with memory="Auto" to query about the document
- Response: "I've uploaded and indexed your documentation. Based on the content, it covers..."

### Example 4: Start a Threaded Conversation
- User: "Start a new conversation with my support assistant"
- Action: Call `backboard_create_thread` with the assistant_id
- Response: "Started a new conversation thread (ID: thread_xxx). You can now send messages to your support assistant."

## Backend Setup

The skill requires a running backend server. To start:

1. Set the `BACKBOARD_API_KEY` environment variable
2. Navigate to the backend directory
3. Run `./start.sh`

The backend will be available at `http://localhost:5100`.

## API Endpoints Reference

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/health` | GET | Health check |
| `/assistants` | GET, POST | List/create assistants |
| `/assistants/{id}` | GET, PATCH, DELETE | Get/update/delete assistant |
| `/assistants/{id}/threads` | GET, POST | List/create threads for assistant |
| `/assistants/{id}/memory` | GET, POST | List/add memories |
| `/assistants/{id}/memory/{mid}` | GET, PATCH, DELETE | Get/update/delete memory |
| `/assistants/{id}/memory/stats` | GET | Memory statistics |
| `/assistants/{id}/documents` | GET, POST | List/upload documents |
| `/threads` | GET | List all threads |
| `/threads/{id}` | GET, DELETE | Get/delete thread |
| `/threads/{id}/messages` | POST | Send message |
| `/threads/{id}/documents` | GET, POST | List/upload thread documents |
| `/documents/{id}/status` | GET | Document processing status |
| `/documents/{id}` | DELETE | Delete document |

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "chrisk60331",
  "slug": "backboard",
  "displayName": "Backboard.io",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770242829996,
    "commit": "https://github.com/clawdbot/skills/commit/9ede11055778a26c08560db7d49c85b15d762d99"
  },
  "history": []
}
```

### backend/api/__init__.py

```python
"""Backboard OpenClaw Skill API."""
```

### backend/api/app.py

```python
"""Flask application for Backboard OpenClaw Skill."""
import os

from dotenv import load_dotenv
from flask import Flask, jsonify

from pydantic import ValidationError

# Load environment variables
load_dotenv()


def create_app() -> Flask:
    """Create and configure the Flask application."""
    app = Flask(__name__)

    # Configuration
    app.config["JSON_SORT_KEYS"] = False

    # Register error handlers
    @app.errorhandler(ValidationError)
    def handle_validation_error(e: ValidationError):
        """Handle Pydantic validation errors."""
        return jsonify({"error": "Validation error", "detail": str(e)}), 400

    @app.errorhandler(ValueError)
    def handle_value_error(e: ValueError):
        """Handle value errors."""
        return jsonify({"error": "Invalid value", "detail": str(e)}), 400

    @app.errorhandler(404)
    def handle_not_found(e):
        """Handle 404 errors."""
        return jsonify({"error": "Not found"}), 404

    @app.errorhandler(500)
    def handle_internal_error(e):
        """Handle 500 errors."""
        return jsonify({"error": "Internal server error", "detail": str(e)}), 500

    # Health check endpoint
    @app.route("/health", methods=["GET"])
    def health():
        """Health check endpoint."""
        api_key_set = bool(os.environ.get("BACKBOARD_API_KEY"))
        return jsonify({
            "status": "healthy" if api_key_set else "unhealthy",
            "api_key_configured": api_key_set,
        })

    # Register blueprints
    from .routes import assistants, threads, memory, documents

    app.register_blueprint(assistants.bp)
    app.register_blueprint(threads.bp)
    app.register_blueprint(memory.bp)
    app.register_blueprint(documents.bp)

    return app


# Create app instance for Flask CLI
app = create_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5100, debug=True)
```

### backend/api/models/__init__.py

```python
"""Pydantic models for API schemas."""
from .schemas import (
    AssistantCreate,
    AssistantResponse,
    AssistantUpdate,
    ThreadCreate,
    ThreadResponse,
    MemoryCreate,
    MemoryResponse,
    MemoryUpdate,
    DocumentResponse,
    MessageCreate,
    MessageResponse,
)

__all__ = [
    "AssistantCreate",
    "AssistantResponse",
    "AssistantUpdate",
    "ThreadCreate",
    "ThreadResponse",
    "MemoryCreate",
    "MemoryResponse",
    "MemoryUpdate",
    "DocumentResponse",
    "MessageCreate",
    "MessageResponse",
]
```

### backend/api/models/schemas.py

```python
"""Pydantic schemas for Backboard API entities."""
import os
from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, Field


# === Assistant Schemas ===


class ToolDefinition(BaseModel):
    """Tool definition for an assistant."""

    type: Literal["function"] = "function"
    function: dict[str, Any]


class AssistantCreate(BaseModel):
    """Request schema for creating an assistant."""

    name: str = Field(..., min_length=1, max_length=255)
    system_prompt: str = Field(..., min_length=1)
    tools: list[ToolDefinition] | None = None
    embedding_provider: str | None = None
    embedding_model_name: str | None = None
    embedding_dims: int | None = None


class AssistantUpdate(BaseModel):
    """Request schema for updating an assistant."""

    name: str | None = Field(None, min_length=1, max_length=255)
    system_prompt: str | None = Field(None, min_length=1)


class AssistantResponse(BaseModel):
    """Response schema for an assistant."""

    assistant_id: str
    name: str
    system_prompt: str | None = None
    created_at: datetime | None = None


# === Thread Schemas ===


class ThreadCreate(BaseModel):
    """Request schema for creating a thread."""

    assistant_id: str


class MessageInThread(BaseModel):
    """Message within a thread response."""

    role: str
    content: str
    created_at: datetime | None = None


class ThreadResponse(BaseModel):
    """Response schema for a thread."""

    thread_id: str
    assistant_id: str
    created_at: datetime | None = None
    messages: list[MessageInThread] | None = None


# === Memory Schemas ===


class MemoryCreate(BaseModel):
    """Request schema for creating a memory."""

    content: str = Field(..., min_length=1)
    metadata: dict[str, Any] | None = None


class MemoryUpdate(BaseModel):
    """Request schema for updating a memory."""

    content: str = Field(..., min_length=1)


class MemoryResponse(BaseModel):
    """Response schema for a memory."""

    id: str
    content: str
    metadata: dict[str, Any] | None = None
    created_at: datetime | None = None


class MemoryListResponse(BaseModel):
    """Response schema for listing memories."""

    memories: list[MemoryResponse]


class MemoryStatsResponse(BaseModel):
    """Response schema for memory statistics."""

    total_memories: int


# === Document Schemas ===


class DocumentResponse(BaseModel):
    """Response schema for a document."""

    document_id: str
    filename: str | None = None
    status: str | None = None
    created_at: datetime | None = None


class DocumentListResponse(BaseModel):
    """Response schema for listing documents."""

    documents: list[DocumentResponse]


# === Message Schemas ===


class MessageCreate(BaseModel):
    """Request schema for sending a message."""

    content: str = Field(..., min_length=1)
    llm_provider: str | None = Field(
        default_factory=lambda: os.getenv("BACKBOARD_DEFAULT_LLM_PROVIDER", "openai")
    )
    model_name: str | None = Field(
        default_factory=lambda: os.getenv("BACKBOARD_DEFAULT_MODEL_NAME", "gpt-5.2")
    )
    memory: Literal["Auto", "Readonly", "off"] | None = "Auto"


class ToolCall(BaseModel):
    """Tool call from a message response."""

    id: str
    function_name: str
    arguments: dict[str, Any]


class MessageResponse(BaseModel):
    """Response schema for a message."""

    content: str | None = None
    status: str | None = None
    run_id: str | None = None
    tool_calls: list[ToolCall] | None = None


# === Generic Responses ===


class DeleteResponse(BaseModel):
    """Response schema for delete operations."""

    success: bool
    message: str


class ErrorResponse(BaseModel):
    """Response schema for errors."""

    error: str
    detail: str | None = None
```

### backend/api/routes/__init__.py

```python
"""API route blueprints."""
from . import assistants, threads, memory, documents

__all__ = ["assistants", "threads", "memory", "documents"]
```

### backend/api/routes/assistants.py

```python
"""Assistant management routes."""
from flask import Blueprint, jsonify, request

from backboard import (
    BackboardAPIError,
    BackboardNotFoundError,
    BackboardValidationError,
)

from ..models.schemas import AssistantCreate, AssistantUpdate
from ..services.backboard import BackboardService

bp = Blueprint("assistants", __name__, url_prefix="/assistants")


def get_service() -> BackboardService:
    """Get a BackboardService instance."""
    return BackboardService()


@bp.route("", methods=["POST"])
def create_assistant():
    """Create a new assistant."""
    try:
        data = AssistantCreate.model_validate(request.json)
        service = get_service()
        result = service.create_assistant(
            name=data.name,
            system_prompt=data.system_prompt,
            tools=[t.model_dump() for t in data.tools] if data.tools else None,
            embedding_provider=data.embedding_provider,
            embedding_model_name=data.embedding_model_name,
            embedding_dims=data.embedding_dims,
        )
        return jsonify(result), 201
    except BackboardValidationError as e:
        return jsonify({"error": "Validation error", "detail": str(e)}), 400
    except BackboardAPIError as e:
        return jsonify({"error": "API error", "detail": str(e)}), 500


@bp.route("", methods=["GET"])
def list_assistants():
    """List all assistants."""
    try:
        skip = request.args.get("skip", 0, type=int)
        limit = request.args.get("limit", 100, type=int)
        service = get_service()
        result = service.list_assistants(skip=skip, limit=limit)
        return jsonify({"assistants": result})
    except BackboardAPIError as e:
        return jsonify({"error": "API error", "detail": str(e)}), 500


@bp.route("/<assistant_id>", methods=["GET"])
def get_assistant(assistant_id: str):
    """Get an assistant by ID."""
    try:
        service = get_service()
        result = service.get_assistant(assistant_id)
        return jsonify(result)
    except BackboardNotFoundError:
        return jsonify({"error": "Not found", "detail": "Assistant not found"}), 404
    except BackboardAPIError as e:
        return jsonify({"error": "API error", "detail": str(e)}), 500


@bp.route("/<assistant_id>", methods=["PATCH"])
def update_assistant(assistant_id: str):
    """Update an assistant."""
    try:
        data = AssistantUpdate.model_validate(request.json)
        service = get_service()
        result = service.update_assistant(
            assistant_id=assistant_id,
            name=data.name,
            system_prompt=data.system_prompt,
        )
        return jsonify(result)
    except BackboardNotFoundError:
        return jsonify({"error": "Not found", "detail": "Assistant not found"}), 404
    except BackboardValidationError as e:
        return jsonify({"error": "Validation error", "detail": str(e)}), 400
    except BackboardAPIError as e:
        return jsonify({"error": "API error", "detail": str(e)}), 500


@bp.route("/<assistant_id>", methods=["DELETE"])
def delete_assistant(assistant_id: str):
    """Delete an assistant."""
    try:
        service = get_service()
        result = service.delete_assistant(assistant_id)
        return jsonify(result)
    except BackboardNotFoundError:
        return jsonify({"error": "Not found", "detail": "Assistant not found"}), 404
    except BackboardAPIError as e:
        return jsonify({"error": "API error", "detail": str(e)}), 500


@bp.route("/<assistant_id>/threads", methods=["POST"])
def create_thread_for_assistant(assistant_id: str):
    """Create a thread for an assistant."""
    try:
        service = get_service()
        result = service.create_thread(assistant_id)
        return jsonify(result), 201
    except BackboardNotFoundError:
        return jsonify({"error": "Not found", "detail": "Assistant not found"}), 404
    except BackboardAPIError as e:
        return jsonify({"error": "API error", "detail": str(e)}), 500


@bp.route("/<assistant_id>/threads", methods=["GET"])
def list_threads_for_assistant(assistant_id: str):
    """List threads for an assistant."""
    try:
        skip = request.args.get("skip", 0, type=int)
        limit = request.args.get("limit", 100, type=int)
        service = get_service()
        result = service.list_threads_for_assistant(
            assistant_id, skip=skip, limit=limit
        )
        return jsonify({"threads": result})
    except BackboardNotFoundError:
        return jsonify({"error": "Not found", "detail": "Assistant not found"}), 404
    except BackboardAPIError as e:
        return jsonify({"error": "API error", "detail": str(e)}), 500
```

### backend/api/routes/documents.py

```python
"""Document management routes."""
import os
import tempfile

from flask import Blueprint, jsonify, request

from backboard import (
    BackboardAPIError,
    BackboardNotFoundError,
    BackboardValidationError,
)

from ..services.backboard import BackboardService

bp = Blueprint("documents", __name__)


def get_service() -> BackboardService:
    """Get a BackboardService instance."""
    return BackboardService()


ALLOWED_EXTENSIONS = {
    "pdf",
    "docx",
    "xlsx",
    "pptx",
    "doc",
    "xls",
    "ppt",
    "txt",
    "csv",
    "md",
    "markdown",
    "py",
    "js",
    "html",
    "css",
    "xml",
    "json",
    "jsonl",
}


def allowed_file(filename: str) -> bool:
    """Check if file extension is allowed."""
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@bp.route("/assistants/<assistant_id>/documents", methods=["POST"])
def upload_document_to_assistant(assistant_id: str):
    """Upload a document to an assistant."""
    try:
        if "file" not in request.files:
            return jsonify({"error": "No file provided"}), 400

        file = request.files["file"]
        if file.filename == "":
            return jsonify({"error": "No file selected"}), 400

        if not allowed_file(file.filename):
            return jsonify({"error": "File type not allowed"}), 400

        # Save to temp file and upload
        with tempfile.NamedTemporaryFile(
            delete=False, suffix=os.path.splitext(file.filename)[1]
        ) as tmp:
            file.save(tmp.name)
            service = get_service()
            result = service.upload_document_to_assistant(assistant_id, tmp.name)
            os.unlink(tmp.name)

        return jsonify(result), 201
    except BackboardNotFoundError:
        return jsonify({"error": "Not found", "detail": "Assistant not found"}), 404
    except BackboardValidationError as e:
        return jsonify({"error": "Validation error", "detail": str(e)}), 400
    except BackboardAPIError as e:
        return jsonify({"error": "API error", "detail": str(e)}), 500


@bp.route("/assistants/<assistant_id>/documents", methods=["GET"])
def list_assistant_documents(assistant_id: str):
    """List documents for an assistant."""
    try:
        service = get_service()
        result = service.list_assistant_documents(assistant_id)
        return jsonify({"documents": result})
    except BackboardNotFoundError:
        return jsonify({"error": "Not found", "detail": "Assistant not found"}), 404
    except BackboardAPIError as e:
        return jsonify({"error": "API error", "detail": str(e)}), 500


@bp.route("/threads/<thread_id>/documents", methods=["POST"])
def upload_document_to_thread(thread_id: str):
    """Upload a document to a thread."""
    try:
        if "file" not in request.files:
            return jsonify({"error": "No file provided"}), 400

        file = request.files["file"]
        if file.filename == "":
            return jsonify({"error": "No file selected"}), 400

        if not allowed_file(file.filename):
            return jsonify({"error": "File type not allowed"}), 400

        # Save to temp file and upload
        with tempfile.NamedTemporaryFile(
            delete=False, suffix=os.path.splitext(file.filename)[1]
        ) as tmp:
            file.save(tmp.name)
            service = get_service()
            result = service.upload_document_to_thread(thread_id, tmp.name)
            os.unlink(tmp.name)

        return jsonify(result), 201
    except BackboardNotFoundError:
        return jsonify({"error": "Not found", "detail": "Thread not found"}), 404
    except BackboardValidationError as e:
        return jsonify({"error": "Validation error", "detail": str(e)}), 400
    except BackboardAPIError as e:
        return jsonify({"error": "API error", "detail": str(e)}), 500


@bp.route("/threads/<thread_id>/documents", methods=["GET"])
def list_thread_documents(thread_id: str):
    """List documents for a thread."""
    try:
        service = get_service()
        result = service.list_thread_documents(thread_id)
        return jsonify({"documents": result})
    except BackboardNotFoundError:
        return jsonify({"error": "Not found", "detail": "Thread not found"}), 404
    except BackboardAPIError as e:
        return jsonify({"error": "API error", "detail": str(e)}), 500


@bp.route("/documents/<document_id>/status", methods=["GET"])
def get_document_status(document_id: str):
    """Get document processing status."""
    try:
        service = get_service()
        result = service.get_document_status(document_id)
        return jsonify(result)
    except BackboardNotFoundError:
        return jsonify({"error": "Not found", "detail": "Document not found"}), 404
    except BackboardAPIError as e:
        return jsonify({"error": "API error", "detail": str(e)}), 500


@bp.route("/documents/<document_id>", methods=["DELETE"])
def delete_document(document_id: str):
    """Delete a document."""
    try:
        service = get_service()
        result = service.delete_document(document_id)
        return jsonify(result)
    except BackboardNotFoundError:
        return jsonify({"error": "Not found", "detail": "Document not found"}), 404
    except BackboardAPIError as e:
        return jsonify({"error": "API error", "detail": str(e)}), 500
```

### backend/api/routes/memory.py

```python
"""Memory management routes."""
from flask import Blueprint, jsonify, request

from backboard import (
    BackboardAPIError,
    BackboardNotFoundError,
    BackboardValidationError,
)

from ..models.schemas import MemoryCreate, MemoryUpdate
from ..services.backboard import BackboardService

bp = Blueprint("memory", __name__, url_prefix="/assistants")


def get_service() -> BackboardService:
    """Get a BackboardService instance."""
    return BackboardService()


@bp.route("/<assistant_id>/memory", methods=["POST"])
def add_memory(assistant_id: str):
    """Add a memory to an assistant."""
    try:
        data = MemoryCreate.model_validate(request.json)
        service = get_service()
        result = service.add_memory(
            assistant_id=assistant_id,
            content=data.content,
            metadata=data.metadata,
        )
        return jsonify(result), 201
    except BackboardNotFoundError:
        return jsonify({"error": "Not found", "detail": "Assistant not found"}), 404
    except BackboardValidationError as e:
        return jsonify({"error": "Validation error", "detail": str(e)}), 400
    except BackboardAPIError as e:
        return jsonify({"error": "API error", "detail": str(e)}), 500


@bp.route("/<assistant_id>/memory", methods=["GET"])
def get_memories(assistant_id: str):
    """Get all memories for an assistant."""
    try:
        service = get_service()
        result = service.get_memories(assistant_id)
        return jsonify({"memories": result})
    except BackboardNotFoundError:
        return jsonify({"error": "Not found", "detail": "Assistant not found"}), 404
    except BackboardAPIError as e:
        return jsonify({"error": "API error", "detail": str(e)}), 500


@bp.route("/<assistant_id>/memory/<memory_id>", methods=["GET"])
def get_memory(assistant_id: str, memory_id: str):
    """Get a specific memory."""
    try:
        service = get_service()
        result = service.get_memory(assistant_id, memory_id)
        return jsonify(result)
    except BackboardNotFoundError:
        return jsonify({"error": "Not found", "detail": "Memory not found"}), 404
    except BackboardAPIError as e:
        return jsonify({"error": "API error", "detail": str(e)}), 500


@bp.route("/<assistant_id>/memory/<memory_id>", methods=["PATCH"])
def update_memory(assistant_id: str, memory_id: str):
    """Update a memory."""
    try:
        data = MemoryUpdate.model_validate(request.json)
        service = get_service()
        result = service.update_memory(
            assistant_id=assistant_id,
            memory_id=memory_id,
            content=data.content,
        )
        return jsonify(result)
    except BackboardNotFoundError:
        return jsonify({"error": "Not found", "detail": "Memory not found"}), 404
    except BackboardValidationError as e:
        return jsonify({"error": "Validation error", "detail": str(e)}), 400
    except BackboardAPIError as e:
        return jsonify({"error": "API error", "detail": str(e)}), 500


@bp.route("/<assistant_id>/memory/<memory_id>", methods=["DELETE"])
def delete_memory(assistant_id: str, memory_id: str):
    """Delete a memory."""
    try:
        service = get_service()
        result = service.delete_memory(assistant_id, memory_id)
        return jsonify(result)
    except BackboardNotFoundError:
        return jsonify({"error": "Not found", "detail": "Memory not found"}), 404
    except BackboardAPIError as e:
        return jsonify({"error": "API error", "detail": str(e)}), 500


@bp.route("/<assistant_id>/memory/stats", methods=["GET"])
def get_memory_stats(assistant_id: str):
    """Get memory statistics for an assistant."""
    try:
        service = get_service()
        result = service.get_memory_stats(assistant_id)
        return jsonify(result)
    except BackboardNotFoundError:
        return jsonify({"error": "Not found", "detail": "Assistant not found"}), 404
    except BackboardAPIError as e:
        return jsonify({"error": "API error", "detail": str(e)}), 500
```

### backend/api/routes/threads.py

```python
"""Thread management routes."""
from flask import Blueprint, jsonify, request

from backboard import (
    BackboardAPIError,
    BackboardNotFoundError,
    BackboardValidationError,
)

from ..models.schemas import MessageCreate
from ..services.backboard import BackboardService

bp = Blueprint("threads", __name__, url_prefix="/threads")


def get_service() -> BackboardService:
    """Get a BackboardService instance."""
    return BackboardService()


@bp.route("", methods=["GET"])
def list_threads():
    """List all threads."""
    try:
        skip = request.args.get("skip", 0, type=int)
        limit = request.args.get("limit", 100, type=int)
        service = get_service()
        result = service.list_threads(skip=skip, limit=limit)
        return jsonify({"threads": result})
    except BackboardAPIError as e:
        return jsonify({"error": "API error", "detail": str(e)}), 500


@bp.route("/<thread_id>", methods=["GET"])
def get_thread(thread_id: str):
    """Get a thread with its messages."""
    try:
        service = get_service()
        result = service.get_thread(thread_id)
        return jsonify(result)
    except BackboardNotFoundError:
        return jsonify({"error": "Not found", "detail": "Thread not found"}), 404
    except BackboardAPIError as e:
        return jsonify({"error": "API error", "detail": str(e)}), 500


@bp.route("/<thread_id>", methods=["DELETE"])
def delete_thread(thread_id: str):
    """Delete a thread."""
    try:
        service = get_service()
        result = service.delete_thread(thread_id)
        return jsonify(result)
    except BackboardNotFoundError:
        return jsonify({"error": "Not found", "detail": "Thread not found"}), 404
    except BackboardAPIError as e:
        return jsonify({"error": "API error", "detail": str(e)}), 500


@bp.route("/<thread_id>/messages", methods=["POST"])
def add_message(thread_id: str):
    """Send a message to a thread."""
    try:
        data = MessageCreate.model_validate(request.json)
        service = get_service()
        result = service.add_message(
            thread_id=thread_id,
            content=data.content,
            llm_provider=data.llm_provider,
            model_name=data.model_name,
            memory=data.memory,
        )
        return jsonify(result)
    except BackboardNotFoundError:
        return jsonify({"error": "Not found", "detail": "Thread not found"}), 404
    except BackboardValidationError as e:
        return jsonify({"error": "Validation error", "detail": str(e)}), 400
    except BackboardAPIError as e:
        return jsonify({"error": "API error", "detail": str(e)}), 500
```

### backend/api/services/__init__.py

```python
"""Service layer for Backboard SDK integration."""
from .backboard import BackboardService

__all__ = ["BackboardService"]
```

### backend/api/services/backboard.py

```python
"""Backboard SDK wrapper service."""
import asyncio
import os
from functools import wraps
from typing import Any, Callable, TypeVar

from backboard import BackboardClient
from backboard import (
    BackboardAPIError,
    BackboardNotFoundError,
    BackboardRateLimitError,
    BackboardValidationError,
)

T = TypeVar("T")


def run_async(func: Callable[..., T]) -> Callable[..., T]:
    """Decorator to run async functions synchronously."""

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> T:
        return asyncio.run(func(*args, **kwargs))

    return wrapper


class BackboardService:
    """Service class for interacting with Backboard API."""

    def __init__(self) -> None:
        """Initialize the Backboard service."""
        api_key = os.environ.get("BACKBOARD_API_KEY")
        if not api_key:
            raise ValueError("BACKBOARD_API_KEY environment variable is not set")
        self._api_key = api_key

    def _get_client(self) -> BackboardClient:
        """Get a new Backboard client instance."""
        return BackboardClient(api_key=self._api_key)

    @staticmethod
    def _default_llm_provider() -> str:
        """Get the default LLM provider for Backboard."""
        return os.getenv("BACKBOARD_DEFAULT_LLM_PROVIDER", "openai")

    @staticmethod
    def _default_model_name() -> str:
        """Get the default model name for Backboard."""
        return os.getenv("BACKBOARD_DEFAULT_MODEL_NAME", "gpt-5.2")

    # === Assistant Operations ===

    @run_async
    async def create_assistant(
        self,
        name: str,
        system_prompt: str,
        tools: list[dict[str, Any]] | None = None,
        embedding_provider: str | None = None,
        embedding_model_name: str | None = None,
        embedding_dims: int | None = None,
    ) -> dict[str, Any]:
        """Create a new assistant."""
        client = self._get_client()
        kwargs: dict[str, Any] = {
            "name": name,
            "description": system_prompt,
        }
        if tools:
            kwargs["tools"] = tools
        if embedding_provider:
            kwargs["embedding_provider"] = embedding_provider
        if embedding_model_name:
            kwargs["embedding_model_name"] = embedding_model_name
        if embedding_dims:
            kwargs["embedding_dims"] = embedding_dims

        assistant = await client.create_assistant(**kwargs)
        return {
            "assistant_id": assistant.assistant_id,
            "name": assistant.name,
            "system_prompt": getattr(assistant, "description", None),
        }

    @run_async
    async def list_assistants(
        self, skip: int = 0, limit: int = 100
    ) -> list[dict[str, Any]]:
        """List all assistants."""
        client = self._get_client()
        assistants = await client.list_assistants(skip=skip, limit=limit)
        return [
            {
                "assistant_id": a.assistant_id,
                "name": a.name,
                "system_prompt": getattr(a, "description", None),
            }
            for a in assistants
        ]

    @run_async
    async def get_assistant(self, assistant_id: str) -> dict[str, Any]:
        """Get an assistant by ID."""
        client = self._get_client()
        assistant = await client.get_assistant(assistant_id)
        return {
            "assistant_id": assistant.assistant_id,
            "name": assistant.name,
            "system_prompt": getattr(assistant, "description", None),
        }

    @run_async
    async def update_assistant(
        self,
        assistant_id: str,
        name: str | None = None,
        system_prompt: str | None = None,
    ) -> dict[str, Any]:
        """Update an assistant."""
        client = self._get_client()
        kwargs: dict[str, Any] = {}
        if name:
            kwargs["name"] = name
        if system_prompt:
            kwargs["description"] = system_prompt

        assistant = await client.update_assistant(assistant_id, **kwargs)
        return {
            "assistant_id": assistant.assistant_id,
            "name": assistant.name,
            "system_prompt": getattr(assistant, "description", None),
        }

    @run_async
    async def delete_assistant(self, assistant_id: str) -> dict[str, Any]:
        """Delete an assistant."""
        client = self._get_client()
        result = await client.delete_assistant(assistant_id)
        return {"success": True, "message": "Assistant deleted successfully"}

    # === Thread Operations ===

    @run_async
    async def create_thread(self, assistant_id: str) -> dict[str, Any]:
        """Create a new thread for an assistant."""
        client = self._get_client()
        thread = await client.create_thread(assistant_id)
        return {
            "thread_id": thread.thread_id,
            "assistant_id": assistant_id,
        }

    @run_async
    async def list_threads(self, skip: int = 0, limit: int = 100) -> list[dict[str, Any]]:
        """List all threads."""
        client = self._get_client()
        threads = await client.list_threads(skip=skip, limit=limit)
        return [
            {
                "thread_id": t.thread_id,
                "assistant_id": getattr(t, "assistant_id", None),
            }
            for t in threads
        ]

    @run_async
    async def list_threads_for_assistant(
        self, assistant_id: str, skip: int = 0, limit: int = 100
    ) -> list[dict[str, Any]]:
        """List threads for a specific assistant."""
        client = self._get_client()
        threads = await client.list_threads_for_assistant(
            assistant_id, skip=skip, limit=limit
        )
        return [
            {
                "thread_id": t.thread_id,
                "assistant_id": assistant_id,
            }
            for t in threads
        ]

    @run_async
    async def get_thread(self, thread_id: str) -> dict[str, Any]:
        """Get a thread with its messages."""
        client = self._get_client()
        thread = await client.get_thread(thread_id)
        messages = []
        if hasattr(thread, "messages") and thread.messages:
            for m in thread.messages:
                messages.append(
                    {
                        "role": getattr(m, "role", "unknown"),
                        "content": getattr(m, "content", ""),
                    }
                )
        return {
            "thread_id": thread.thread_id,
            "assistant_id": getattr(thread, "assistant_id", None),
            "messages": messages,
        }

    @run_async
    async def delete_thread(self, thread_id: str) -> dict[str, Any]:
        """Delete a thread."""
        client = self._get_client()
        await client.delete_thread(thread_id)
        return {"success": True, "message": "Thread deleted successfully"}

    # === Message Operations ===

    @run_async
    async def add_message(
        self,
        thread_id: str,
        content: str,
        llm_provider: str | None = None,
        model_name: str | None = None,
        memory: str | None = "Auto",
    ) -> dict[str, Any]:
        """Send a message to a thread."""
        client = self._get_client()
        if not llm_provider:
            llm_provider = self._default_llm_provider()
        if not model_name:
            model_name = self._default_model_name()
        response = await client.add_message(
            thread_id=thread_id,
            content=content,
            llm_provider=llm_provider,
            model_name=model_name,
            memory=memory,
            stream=False,
        )
        result: dict[str, Any] = {
            "content": getattr(response, "content", None),
            "status": getattr(response, "status", None),
            "run_id": getattr(response, "run_id", None),
        }
        if hasattr(response, "tool_calls") and response.tool_calls:
            result["tool_calls"] = [
                {
                    "id": tc.id,
                    "function_name": tc.function.name,
                    "arguments": tc.function.parsed_arguments,
                }
                for tc in response.tool_calls
            ]
        return result

    # === Memory Operations ===

    @run_async
    async def add_memory(
        self,
        assistant_id: str,
        content: str,
        metadata: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Add a memory to an assistant."""
        client = self._get_client()
        kwargs: dict[str, Any] = {
            "assistant_id": assistant_id,
            "content": content,
        }
        if metadata:
            kwargs["metadata"] = metadata
        await client.add_memory(**kwargs)
        return {"success": True, "content": content}

    @run_async
    async def get_memories(self, assistant_id: str) -> list[dict[str, Any]]:
        """Get all memories for an assistant."""
        client = self._get_client()
        memories = await client.get_memories(assistant_id)
        return [
            {
                "id": m.id,
                "content": m.content,
                "metadata": getattr(m, "metadata", None),
            }
            for m in memories.memories
        ]

    @run_async
    async def get_memory(self, assistant_id: str, memory_id: str) -> dict[str, Any]:
        """Get a specific memory."""
        client = self._get_client()
        memory = await client.get_memory(assistant_id, memory_id)
        return {
            "id": memory.id,
            "content": memory.content,
            "metadata": getattr(memory, "metadata", None),
        }

    @run_async
    async def update_memory(
        self,
        assistant_id: str,
        memory_id: str,
        content: str,
    ) -> dict[str, Any]:
        """Update a memory."""
        client = self._get_client()
        await client.update_memory(
            assistant_id=assistant_id,
            memory_id=memory_id,
            content=content,
        )
        return {"success": True, "content": content}

    @run_async
    async def delete_memory(self, assistant_id: str, memory_id: str) -> dict[str, Any]:
        """Delete a memory."""
        client = self._get_client()
        await client.delete_memory(assistant_id, memory_id)
        return {"success": True, "message": "Memory deleted successfully"}

    @run_async
    async def get_memory_stats(self, assistant_id: str) -> dict[str, Any]:
        """Get memory statistics for an assistant."""
        client = self._get_client()
        stats = await client.get_memory_stats(assistant_id)
        return {"total_memories": stats.total_memories}

    # === Document Operations ===

    @run_async
    async def upload_document_to_assistant(
        self, assistant_id: str, file_path: str
    ) -> dict[str, Any]:
        """Upload a document to an assistant."""
        client = self._get_client()
        document = await client.upload_document_to_assistant(
            assistant_id=assistant_id,
            file_path=file_path,
        )
        return {
            "document_id": document.document_id,
            "filename": getattr(document, "filename", None),
            "status": getattr(document, "status", None),
        }

    @run_async
    async def upload_document_to_thread(
        self, thread_id: str, file_path: str
    ) -> dict[str, Any]:
        """Upload a document to a thread."""
        client = self._get_client()
        document = await client.upload_document_to_thread(
            thread_id=thread_id,
            file_path=file_path,
        )
        return {
            "document_id": document.document_id,
            "filename": getattr(document, "filename", None),
            "status": getattr(document, "status", None),
        }

    @run_async
    async def list_assistant_documents(
        self, assistant_id: str
    ) -> list[dict[str, Any]]:
        """List documents for an assistant."""
        client = self._get_client()
        documents = await client.list_assistant_documents(assistant_id)
        return [
            {
                "document_id": d.document_id,
                "filename": getattr(d, "filename", None),
                "status": getattr(d, "status", None),
            }
            for d in documents
        ]

    @run_async
    async def list_thread_documents(self, thread_id: str) -> list[dict[str, Any]]:
        """List documents for a thread."""
        client = self._get_client()
        documents = await client.list_thread_documents(thread_id)
        return [
            {
                "document_id": d.document_id,
                "filename": getattr(d, "filename", None),
                "status": getattr(d, "status", None),
            }
            for d in documents
        ]

    @run_async
    async def get_document_status(self, document_id: str) -> dict[str, Any]:
        """Get document processing status."""
        client = self._get_client()
        document = await client.get_document_status(document_id)
        return {
            "document_id": document.document_id,
            "filename": getattr(document, "filename", None),
            "status": getattr(document, "status", None),
        }

    @run_async
    async def delete_document(self, document_id: str) -> dict[str, Any]:
        """Delete a document."""
        client = self._get_client()
        await client.delete_document(document_id)
        return {"success": True, "message": "Document deleted successfully"}


# Export error classes for route handlers
__all__ = [
    "BackboardService",
    "BackboardAPIError",
    "BackboardNotFoundError",
    "BackboardRateLimitError",
    "BackboardValidationError",
]
```

### backend/pyproject.toml

```toml
[project]
name = "backboard-openclaw-skill"
version = "0.1.0"
description = "OpenClaw skill backend for Backboard.io integration"
readme = "README.md"
requires-python = ">=3.10"
dependencies = [
    "flask>=3.0.0",
    "backboard-sdk>=1.4.11",
    "pydantic>=2.0.0",
    "python-dotenv>=1.0.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=8.0.0",
    "pytest-asyncio>=0.23.0",
]

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"


[tool.hatch.build.targets.wheel]
packages = ["."]
```

### backend/start.sh

```shell
#!/bin/bash
set -e

# Clear any local state
echo "Starting Backboard OpenClaw Skill Backend..."

# Validate required environment variable
if [ -z "$BACKBOARD_API_KEY" ]; then
    echo "ERROR: BACKBOARD_API_KEY environment variable is not set"
    echo "Please set it with: export BACKBOARD_API_KEY=your_api_key"
    exit 1
fi

echo "BACKBOARD_API_KEY is set"

# Change to script directory
cd "$(dirname "$0")"

# Install dependencies if needed
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    uv venv
fi

echo "Installing dependencies..."
uv pip install -e .

# Run the Flask app
echo "Starting Flask server on port 5100..."
export FLASK_APP="${FLASK_APP:-api.app}"
export FLASK_ENV="${FLASK_ENV:-development}"
uv run flask run --host=0.0.0.0 --port=5100
```

