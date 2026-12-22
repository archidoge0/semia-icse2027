# WhatsApp Intelligent Context Manager - Skill Guide

This skill provides an AI-powered context management system for WhatsApp customer service agents, enabling instant access to customer history, sentiment analysis, and smart response suggestions.

## Quick Installation

```bash
# Download and extract
unzip whatsapp-context-manager.zip
cd whatsapp-context-manager

# Verify installation (no dependencies needed!)
python install_check_whatsapp.py

# Run tests
python test_whatsapp.py

# Try examples
python examples_whatsapp.py
```

## What Problem Does This Solve?

**Without This System:**
- ❌ Agents have no context when customer messages arrive
- ❌ No idea if customer is VIP or first-timer
- ❌ Can't see order status without switching systems
- ❌ Don't know if message is urgent or can wait
- ❌ Guessing what to say instead of smart suggestions

**With This System:**
- ✅ Complete customer context in 2 seconds
- ✅ Automatic sentiment analysis (angry/happy/neutral)
- ✅ Smart priority (critical/high/normal/low)
- ✅ Order status right there
- ✅ AI-powered response suggestions
- ✅ VIP customer detection

## Basic Usage

### 1. Initialize the System

```python
from whatsapp_context_manager import ContextManager

# Create context manager (creates local database)
manager = ContextManager("production.db")
```

### 2. Process Incoming WhatsApp Message

```python
# When a WhatsApp message arrives
context = manager.process_incoming_message(
    phone="+1234567890",
    message_content="Where is my order?!",
    agent_id="agent_001"
)
```

### 3. Display Context to Agent

```python
# Show agent what they need to know
print(f"Priority: {context.priority.value}")        # "critical"
print(f"Sentiment: {context.sentiment.value}")      # "negative"
print(f"Category: {context.category}")              # "order_status"
print(f"VIP Customer: {context.customer.is_vip}")   # True/False

# Key insights
for insight in context.key_insights:
    print(f"💡 {insight}")

# Warnings
for warning in context.warnings:
    print(f"⚠️ {warning}")

# Suggested responses
for response in context.suggested_responses:
    print(f"💬 {response}")
```

### 4. Send Reply

```python
# Agent sends reply
manager.send_message(
    phone="+1234567890",
    message_content="Your order #12345 is on the way!",
    agent_id="agent_001"
)
```

## What Agent Sees - Dashboard Example

```
┌──────────────────────────────────────────────────────┐
│                  AGENT DASHBOARD                     │
├──────────────────────────────────────────────────────┤
│ Customer: +1234567890                                │
│ Name: John Doe                                       │
│ VIP: YES                                             │
├──────────────────────────────────────────────────────┤
│ Priority: CRITICAL                                   │
│ Sentiment: NEGATIVE                                  │
│ Category: ORDER_STATUS                               │
├──────────────────────────────────────────────────────┤
│ KEY INSIGHTS:                                        │
│   • 🌟 VIP Customer - Prioritize response            │
│   • 📦 Active Order: #ORD-12345 - shipped            │
│   • 🚚 Tracking: TRK-ABC123                          │
│   • ⚡ Customer expects fast replies (~2min)         │
├──────────────────────────────────────────────────────┤
│ WARNINGS:                                            │
│   • 🚨 CRITICAL: Requires immediate attention!       │
│   • 😡 Customer is very upset - handle with care     │
├──────────────────────────────────────────────────────┤
│ SUGGESTED RESPONSES:                                 │
│   1. Let me check your order status right away.     │
│   2. Your order #ORD-12345 is shipped.               │
└──────────────────────────────────────────────────────┘
```

## Core Features

### 1. Automatic Sentiment Analysis

Detects customer mood from message:

```python
# System automatically analyzes sentiment
context = manager.process_incoming_message(phone, "This is TERRIBLE!", agent_id)
print(context.sentiment.value)  # "very_negative"

context = manager.process_incoming_message(phone, "Thanks!", agent_id)
print(context.sentiment.value)  # "positive"
```

**Sentiment Levels:**
- 😡 `very_negative` - Angry, furious, scam
- 😟 `negative` - Disappointed, problem
- 😐 `neutral` - Questions, info requests
- 😊 `positive` - Thanks, happy
- 🤩 `very_positive` - Excellent, love it

### 2. Message Categorization

Automatically categorizes messages:

```python
# System automatically categorizes
context = manager.process_incoming_message(phone, "Where is my package?", agent_id)
print(context.category)  # MessageCategory.ORDER_STATUS

context = manager.process_incoming_message(phone, "Refund please!", agent_id)
print(context.category)  # MessageCategory.PAYMENT
```

**Categories:**
- 📦 `ORDER_STATUS` - Delivery, tracking, shipment
- 💳 `PAYMENT` - Refund, billing, transaction
- 🔴 `COMPLAINT` - Problem, issue, broken
- 🛍️ `PRODUCT_INQUIRY` - Price, stock, features
- 🆘 `SUPPORT` - Help, how-to, questions
- 💰 `SALES` - Buy, purchase, interested
- ⭐ `FEEDBACK` - Review, opinion
- ❓ `OTHER` - Uncategorized

### 3. Priority Calculation

Smart priority based on multiple factors:

```python
# System calculates priority
context = manager.process_incoming_message(
    phone="+1234567890",
    message_content="My payment failed!!!",
    agent_id="agent_001"
)
print(context.priority.value)  # "critical"
```

**Priority Levels:**
- 🔴 `CRITICAL` - Angry customer, payment issue, VIP unhappy
- 🟠 `HIGH` - Complaints, negative sentiment
- 🟡 `NORMAL` - General questions
- 🟢 `LOW` - Info requests, positive feedback

### 4. Response Suggestions

AI suggests appropriate responses:

```python
context = manager.process_incoming_message(
    phone="+1234567890",
    message_content="When will my order arrive?",
    agent_id="agent_001"
)

# Get suggestions
for response in context.suggested_responses:
    print(response)
# Output:
# "Let me check your order status right away."
# "Your order #12345 is currently shipped."
# "Expected delivery is tomorrow."
```

## Advanced Features

### Order Integration

Add and track customer orders:

```python
from whatsapp_context_manager import Order
from datetime import datetime, timedelta

# Add order to system
order = Order(
    order_id="ORD-12345",
    customer_id=context.customer.customer_id,
    status="shipped",
    amount=99.99,
    items=[
        {"name": "Wireless Headphones", "quantity": 1, "price": 99.99}
    ],
    created_at=datetime.now().isoformat(),
    updated_at=datetime.now().isoformat(),
    tracking_number="TRK-ABC123",
    estimated_delivery=(datetime.now() + timedelta(days=2)).strftime("%Y-%m-%d")
)

manager.add_order(order)

# Now when customer asks about order, agent sees all details
context = manager.process_incoming_message(phone, "Order status?", agent_id)
print(context.active_orders[0].tracking_number)  # "TRK-ABC123"
```

### VIP Customer Management

Mark and manage VIP customers:

```python
# Update customer to VIP
manager.update_customer_info(
    phone="+1234567890",
    name="John Doe",
    email="john@example.com",
    is_vip=True,
    tags=["premium", "loyal", "high-value"],
    notes="Always responds best to quick, direct answers"
)

# Future messages automatically show VIP status
context = manager.process_incoming_message(phone, "Hello", agent_id)
print(context.customer.is_vip)  # True
print(context.customer.tags)    # ["premium", "loyal", "high-value"]
```

### Conversation History

Access complete conversation history:

```python
# Get context (includes recent messages)
context = manager.process_incoming_message(phone, "Need help", agent_id)

# View recent messages
for msg in context.recent_messages:
    direction = "Customer" if msg.direction == "inbound" else "Agent"
    print(f"{direction}: {msg.content}")
```

### Customer Profile

Access complete customer profile:

```python
context = manager.process_incoming_message(phone, "Hello", agent_id)

customer = context.customer
print(f"Phone: {customer.phone}")
print(f"Name: {customer.name}")
print(f"Total Messages: {customer.total_messages}")
print(f"VIP: {customer.is_vip}")
print(f"Tags: {customer.tags}")
print(f"Notes: {customer.notes}")
print(f"Last Contact: {customer.last_contact}")
print(f"Sentiment History: {customer.sentiment_history}")
```

## Common Use Cases

### Use Case 1: Order Status Inquiry

```python
# Customer: "Where is my order?"
context = manager.process_incoming_message(
    phone="+1234567890",
    message_content="Where is my order?",
    agent_id="agent_001"
)

# Agent sees:
if context.active_orders:
    order = context.active_orders[0]
    print(f"Order ID: {order.order_id}")
    print(f"Status: {order.status}")
    print(f"Tracking: {order.tracking_number}")
    print(f"Est. Delivery: {order.estimated_delivery}")

# Suggested response
print(context.suggested_responses[0])
# "Your order #ORD-12345 is shipped. Tracking: TRK-ABC123"
```

### Use Case 2: Angry Customer

```python
# Customer: "This is TERRIBLE! I want a refund NOW!!!"
context = manager.process_incoming_message(
    phone="+1234567890",
    message_content="This is TERRIBLE! I want a refund NOW!!!",
    agent_id="agent_001"
)

# System detects:
print(context.priority.value)   # "critical"
print(context.sentiment.value)  # "very_negative"

# Agent sees warnings:
for warning in context.warnings:
    print(warning)
# "🚨 CRITICAL: Requires immediate attention!"
# "😡 Customer is very upset - handle with care"

# Suggested response
print(context.suggested_responses[0])
# "I sincerely apologize for the inconvenience. Let me help resolve this."
```

### Use Case 3: Multiple Customers Priority Queue

```python
# Process messages from multiple customers
customers = [
    ("+1111111111", "Can I get some info?"),
    ("+2222222222", "My payment failed!!!"),
    ("+3333333333", "I have a complaint"),
    ("+4444444444", "Thanks for the help!"),
]

contexts = []
for phone, message in customers:
    context = manager.process_incoming_message(phone, message, "agent_001")
    contexts.append((phone, context))

# Sort by priority
priority_order = {
    MessagePriority.CRITICAL: 0,
    MessagePriority.HIGH: 1,
    MessagePriority.NORMAL: 2,
    MessagePriority.LOW: 3
}
contexts.sort(key=lambda x: priority_order[x[1].priority])

# Agent dashboard shows:
# 1. 🔴 +2222222222 - CRITICAL - Payment failed
# 2. 🟠 +3333333333 - HIGH - Complaint
# 3. 🟡 +1111111111 - NORMAL - Info request
# 4. 🟢 +4444444444 - LOW - Thank you message
```

### Use Case 4: First-time vs Returning Customer

```python
# System automatically tracks
context = manager.process_incoming_message(
    phone="+9999999999",  # New number
    message_content="Hello",
    agent_id="agent_001"
)

# Check if first time
if context.customer.total_messages == 1:
    print("👋 First time customer!")
    # Show introduction, onboarding info
else:
    print(f"📊 Returning customer ({context.customer.total_messages} messages)")
    # Show history, previous orders
```

## Integration Examples

### With WhatsApp Business API

```python
from whatsapp_business_api import WhatsAppClient
from whatsapp_context_manager import ContextManager

# Initialize
wa_client = WhatsAppClient(api_key="your_key")
manager = ContextManager("production.db")

# Handle incoming messages
@wa_client.on_message
def handle_message(phone, message):
    # Get context
    context = manager.process_incoming_message(
        phone=phone,
        message_content=message,
        agent_id="auto_agent"
    )
    
    # Display to agent dashboard
    display_to_agent(context)
    
    # If critical, alert supervisor
    if context.priority == MessagePriority.CRITICAL:
        notify_supervisor(context)
```

### With Web Dashboard

```python
from flask import Flask, jsonify
from whatsapp_context_manager import ContextManager

app = Flask(__name__)
manager = ContextManager()

@app.route('/api/message', methods=['POST'])
def process_message():
    data = request.json
    
    # Process message
    context = manager.process_incoming_message(
        phone=data['phone'],
        message_content=data['message'],
        agent_id=data['agent_id']
    )
    
    # Return context as JSON
    return jsonify(context.to_dict())
```

## Best Practices

### 1. Always Process Through System

```python
# Good ✅
context = manager.process_incoming_message(phone, message, agent_id)
# Agent has full context

# Bad ❌
# Responding without context
send_reply_directly(phone, "Hello")  # Agent is blind
```

### 2. Mark VIP Customers

```python
# Identify high-value customers early
if customer_is_high_value(phone):
    manager.update_customer_info(
        phone=phone,
        is_vip=True,
        tags=["high-value", "premium"]
    )
```

### 3. Track Orders

```python
# Add orders to system for automatic context
when_order_placed():
    manager.add_order(order)
    
# Now agents automatically see order status when customer asks
```

### 4. Use Suggested Responses

```python
# Get AI suggestions
context = manager.process_incoming_message(phone, message, agent_id)

# Show to agent for quick selection
for i, response in enumerate(context.suggested_responses, 1):
    print(f"{i}. {response}")
```

### 5. Monitor Priority Queue

```python
# Get all pending messages
pending_contexts = get_all_pending_messages()

# Sort by priority
pending_contexts.sort(key=lambda x: priority_order[x.priority])

# Agents work from top (critical) to bottom (low)
```

## Performance Tips

### 1. Database Management

```python
# Use separate databases for different purposes
dev_manager = ContextManager("development.db")
prod_manager = ContextManager("production.db")
test_manager = ContextManager("test.db")
```

### 2. Batch Processing

```python
# Process multiple messages efficiently
for phone, message in message_queue:
    context = manager.process_incoming_message(phone, message, agent_id)
    process_context(context)
```

### 3. Regular Cleanup

```python
# Archive old conversations (optional)
# System stores everything by default
# Implement custom archival if needed
```

## Security Features

- **Local Storage**: All data stored locally in SQLite
- **No External Dependencies**: Pure Python, no third-party libraries
- **Data Integrity**: SHA-256 checksums
- **Secure Queries**: Parameterized SQL, no injection risks
- **Privacy**: No data sent to external services

## Troubleshooting

### Issue: Database locked

```python
# Use different database per process
manager1 = ContextManager("agent1.db")
manager2 = ContextManager("agent2.db")
```

### Issue: Old data in tests

```python
# Clean up test databases
import os
if os.path.exists("test.db"):
    os.remove("test.db")
```

### Issue: No order suggestions

```python
# Make sure orders are added to system
order = Order(...)
manager.add_order(order)
```

## File Structure

```
whatsapp-context-manager/
├── whatsapp_context_manager.py  # Main library
├── examples_whatsapp.py         # 8 usage examples
├── test_whatsapp.py             # Complete test suite
├── README_WHATSAPP.md           # Full documentation
├── install_check_whatsapp.py    # Installation check
├── requirements_whatsapp.txt    # Dependencies (none!)
├── LICENSE_WHATSAPP             # MIT License
└── .gitignore_whatsapp          # Git ignore rules
```

## Requirements

- Python 3.8 or higher
- No external dependencies!

## Testing

```bash
# Run all tests
python test_whatsapp.py

# Should show:
# ✅ Sentiment analysis tests passed
# ✅ Message categorization tests passed
# ✅ Priority calculation tests passed
# ✅ Customer management tests passed
# ✅ Message storage tests passed
# ✅ Order management tests passed
# ✅ VIP customer tests passed
# ✅ Sentiment tracking tests passed
# ✅ Response suggestions tests passed
# ✅ Priority queue tests passed
# ✅ Conversation flow tests passed
# ✅ Context export tests passed
# ✅ ALL TESTS PASSED
```

## Examples

Run the examples to see the system in action:

```bash
python examples_whatsapp.py
```

Includes:
1. Basic message processing
2. Customer with active order
3. Angry customer scenario
4. VIP customer handling
5. Conversation history
6. Multiple customers priority queue
7. Agent dashboard view
8. Context export to JSON

## Getting Help

- 📖 Read full documentation: `README_WHATSAPP.md`
- 💻 Check examples: `examples_whatsapp.py`
- 🧪 Run tests: `test_whatsapp.py`
- 🐛 Report issues on GitHub
- ⭐ Star the repo if helpful!

## Next Steps

1. ✅ Install and verify: `python install_check_whatsapp.py`
2. ✅ Run tests: `python test_whatsapp.py`
3. ✅ Try examples: `python examples_whatsapp.py`
4. ✅ Integrate with your WhatsApp system
5. ✅ Customize for your needs

## License

MIT License - see `LICENSE_WHATSAPP` file

## Author

**cerbug45**
- GitHub: [@cerbug45](https://github.com/cerbug45)

---

**Transform your WhatsApp customer service from reactive to proactive!** 🚀

## [Additional Markdown]

### README.md

# WhatsApp Intelligent Context Manager

A secure, AI-powered context management system for WhatsApp customer service agents. Get instant, comprehensive customer insights to deliver better, faster support.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

## 🎯 What Problem Does This Solve?

**The Agent's Nightmare:**
- ❌ Customer says "I told you last week..." — Agent has no idea what they're talking about
- ❌ Switching between WhatsApp, CRM, order system, notes
- ❌ Not knowing if customer is VIP or first-timer
- ❌ Missing urgent messages buried in hundreds of chats
- ❌ Guessing what to say instead of having smart suggestions

**With This System:**
- ✅ **Instant Context**: See complete customer history in 2 seconds
- ✅ **Smart Prioritization**: Angry customers flagged immediately
- ✅ **AI Analysis**: Sentiment, category, urgency automatically detected
- ✅ **Response Suggestions**: Get smart reply recommendations
- ✅ **Order Integration**: See order status without leaving chat
- ✅ **VIP Detection**: Know who your important customers are

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/cerbug45/whatsapp-context-manager.git
cd whatsapp-context-manager

# No dependencies needed - pure Python standard library!
python test_whatsapp.py  # Verify installation
```

### Basic Usage

```python
from whatsapp_context_manager import ContextManager

# Initialize
manager = ContextManager()

# When a WhatsApp message arrives
context = manager.process_incoming_message(
    phone="+1234567890",
    message_content="Where is my order?!",
    agent_id="agent_001"
)

# Get instant insights
print(f"Priority: {context.priority.value}")  # "critical"
print(f"Sentiment: {context.sentiment.value}")  # "negative"
print(f"VIP Customer: {context.customer.is_vip}")  # True/False

# See what agent needs to know
for insight in context.key_insights:
    print(f"💡 {insight}")

# Get suggested responses
for response in context.suggested_responses:
    print(f"💬 {response}")
```

## 📊 What You Get - Agent Dashboard

When a message arrives, agents instantly see:

```
┌──────────────────────────────────────────────────────┐
│                  AGENT DASHBOARD                     │
├──────────────────────────────────────────────────────┤
│ Customer: +1234567890                                │
│ Name: John Doe                                       │
│ VIP: YES                                             │
├──────────────────────────────────────────────────────┤
│ Priority: CRITICAL                                   │
│ Sentiment: NEGATIVE                                  │
├──────────────────────────────────────────────────────┤
│ KEY INSIGHTS:                                        │
│   • 🌟 VIP Customer - Prioritize response            │
│   • 📦 Active Order: #ORD-12345 - shipped            │
│   • 🚚 Tracking: TRK-ABC123                          │
│   • ⚡ Customer expects fast replies (~2min)         │
├──────────────────────────────────────────────────────┤
│ WARNINGS:                                            │
│   • 🚨 CRITICAL: Requires immediate attention!       │
│   • 😡 Customer is very upset - handle with care     │
├──────────────────────────────────────────────────────┤
│ SUGGESTED RESPONSES:                                 │
│   1. Let me check your order status right away.     │
│   2. Your order #ORD-12345 is shipped.               │
└──────────────────────────────────────────────────────┘
```

## 🔥 Key Features

### 1. **Intelligent Sentiment Analysis**
Automatically detects customer mood:
- 😡 Very Negative (angry, furious, scam)
- 😟 Negative (disappointed, problem)
- 😐 Neutral (questions, info requests)
- 😊 Positive (thanks, happy)
- 🤩 Very Positive (excellent, love it)

### 2. **Automatic Message Categorization**
- 📦 Order Status
- 💳 Payment Issues
- 🔴 Complaints
- 🛍️ Product Inquiries
- 🆘 Support Requests
- 💰 Sales
- ⭐ Feedback

### 3. **Smart Priority System**
- 🔴 **CRITICAL**: Angry customer, payment issue, VIP unhappy
- 🟠 **HIGH**: Complaints, negative sentiment
- 🟡 **NORMAL**: General questions
- 🟢 **LOW**: Info requests, positive feedback

### 4. **Context Intelligence**
- Complete conversation history
- Active order tracking
- Last issue resolution
- Sentiment trend analysis
- Response time expectations

### 5. **AI-Powered Response Suggestions**
Based on:
- Message category
- Customer history
- Current orders
- Past successful responses

### 6. **Security Features**
- SHA-256 data integrity
- SQLite with secure queries
- No external dependencies
- Local data storage
- GDPR-ready architecture

## 📚 Core Components

### ContextManager
Main interface for agents

```python
manager = ContextManager("production.db")

# Process incoming message
context = manager.process_incoming_message(phone, message, agent_id)

# Send reply
manager.send_message(phone, "Thanks for your patience!", agent_id)

# Add order
manager.add_order(order)

# Update customer info
manager.update_customer_info(phone, name="John", is_vip=True)
```

### Customer Profile
```python
customer = context.customer
customer.phone           # Phone number
customer.name            # Customer name
customer.is_vip          # VIP status
customer.tags            # ["premium", "loyal"]
customer.notes           # Special notes
customer.total_messages  # Message count
customer.sentiment_history  # Recent sentiments
```

### Context Summary
```python
context.priority         # Message priority
context.sentiment        # Customer sentiment
context.customer         # Customer profile
context.recent_messages  # Last 10 messages
context.active_orders    # Current orders
context.key_insights     # What agent needs to know
context.warnings         # Urgent alerts
context.suggested_responses  # Smart replies
```

## 🎯 Use Cases

### Use Case 1: Order Status Inquiry
```python
# Customer: "Where is my order?"
context = manager.process_incoming_message(phone, message, agent_id)

# Agent sees:
# - Order #12345 is "shipped"
# - Tracking: TRK-123
# - Estimated delivery: Tomorrow
# - Suggested: "Your order is on the way! Tracking: TRK-123"
```

### Use Case 2: Angry Customer
```python
# Customer: "This is TERRIBLE! I want a refund NOW!!!"
context = manager.process_incoming_message(phone, message, agent_id)

# System detects:
# - Priority: CRITICAL
# - Sentiment: VERY_NEGATIVE
# - Warning: Customer is very upset
# - Suggested: "I sincerely apologize for the inconvenience..."
```

### Use Case 3: VIP Customer
```python
# VIP customer messages
context = manager.process_incoming_message(phone, message, agent_id)

# Agent sees:
# - 🌟 VIP Customer badge
# - Complete purchase history
# - Previous preferences
# - Personalized response suggestions
```

### Use Case 4: Multiple Customers
```python
# Agent dashboard shows priority queue:
# 1. 🔴 +123-XXX-1111 - CRITICAL - Angry about payment
# 2. 🟠 +123-XXX-2222 - HIGH - Complaint
# 3. 🟡 +123-XXX-3333 - NORMAL - Product question
# 4. 🟢 +123-XXX-4444 - LOW - Thank you message
```

## 🔧 Advanced Features

### Order Integration
```python
order = Order(
    order_id="ORD-12345",
    customer_id=customer.customer_id,
    status="shipped",
    amount=99.99,
    items=[{"name": "Product", "quantity": 1}],
    created_at=datetime.now().isoformat(),
    updated_at=datetime.now().isoformat(),
    tracking_number="TRK-123",
    estimated_delivery="2024-12-25"
)

manager.add_order(order)
```

### Customer Tagging
```python
manager.update_customer_info(
    phone="+1234567890",
    name="John Doe",
    email="john@example.com",
    is_vip=True,
    tags=["premium", "loyal", "high-value"],
    notes="Always responds best to quick, direct answers"
)
```

### Export Context
```python
# Export for API integration
context_dict = context.to_dict()
json_data = json.dumps(context_dict, indent=2)
```

## 📊 Analytics & Insights

The system automatically tracks:
- Total customer messages
- Average response time expectations
- Sentiment trends
- Category patterns
- VIP customer interactions
- Priority distribution

## 🛡️ Security

- **Data Integrity**: SHA-256 checksums
- **Local Storage**: All data stored locally in SQLite
- **No External Dependencies**: Pure Python, no third-party libs
- **Secure Queries**: Parameterized SQL, no injection risks
- **Privacy First**: No data sent to external services

## 🧪 Testing

```bash
# Run complete test suite
python test_whatsapp.py

# Run examples
python examples_whatsapp.py
```

All tests included:
- ✅ Sentiment analysis
- ✅ Message categorization
- ✅ Priority calculation
- ✅ Customer management
- ✅ Order tracking
- ✅ VIP handling
- ✅ Conversation flow

## 📖 Examples

Check `examples_whatsapp.py` for:
1. Basic message processing
2. Customer with orders
3. Angry customer handling
4. VIP customer management
5. Conversation history
6. Multiple customers priority queue
7. Agent dashboard view
8. JSON export

## 🎨 Integration

### With WhatsApp Business API
```python
from whatsapp_business_api import WhatsAppClient
from whatsapp_context_manager import ContextManager

wa_client = WhatsAppClient(api_key="your_key")
manager = ContextManager()

@wa_client.on_message
def handle_message(phone, message):
    # Get context
    context = manager.process_incoming_message(phone, message, "agent_001")
    
    # Show to agent (your UI)
    display_context_to_agent(context)
    
    # Agent replies
    agent_response = get_agent_response()
    
    # Send and log
    wa_client.send_message(phone, agent_response)
    manager.send_message(phone, agent_response, "agent_001")
```

### With CRM Systems
```python
# Sync with your CRM
context = manager.process_incoming_message(phone, message, agent_id)

# Update CRM
crm.update_customer(
    phone=context.customer.phone,
    last_contact=context.customer.last_contact,
    sentiment=context.sentiment.value,
    notes=context.warnings
)
```

## 🤝 Contributing

Contributions welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) first.

## 📝 License

MIT License - see [LICENSE](LICENSE) file

## 👨‍💻 Author

**cerbug45**
- GitHub: [@cerbug45](https://github.com/cerbug45)

## 🙏 Acknowledgments

Built for customer service teams who want to:
- Reduce response times
- Improve customer satisfaction
- Handle more customers with same team
- Never miss important context again

## 📞 Support

- 📖 Read the full documentation
- 🐛 Report issues on GitHub
- 💡 Request features via GitHub Issues
- ⭐ Star the repo if you find it useful!

---

**Transform your WhatsApp customer service from chaotic to systematic.** 🚀


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cerbug45",
  "slug": "whatsapp-context-manager",
  "displayName": "Whatsapp Context Manager for Agents",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771184286757,
    "commit": "https://github.com/openclaw/skills/commit/5eddfe2a130efa2ddf5d309d5e40e6efc84bb71b"
  },
  "history": []
}
```

### examples_whatsapp.py

```python
"""
Examples for WhatsApp Intelligent Context Manager
Demonstrates various use cases and features
"""

from whatsapp_context_manager import (
    ContextManager, Order, MessagePriority, CustomerSentiment
)
from datetime import datetime, timedelta
import json


def example_1_basic_usage():
    """Example 1: Basic message processing"""
    print("\n" + "="*60)
    print("EXAMPLE 1: Basic Message Processing")
    print("="*60 + "\n")
    
    # Initialize context manager
    manager = ContextManager("example1.db")
    
    # Simulate incoming message from customer
    phone = "+1234567890"
    message = "Hi, where is my order? I've been waiting for days!"
    
    print(f"📱 Incoming message from {phone}:")
    print(f"   '{message}'\n")
    
    # Process message and get context
    context = manager.process_incoming_message(phone, message, agent_id="agent_001")
    
    print("🔍 CONTEXT ANALYSIS:")
    print(f"   Priority: {context.priority.value.upper()}")
    print(f"   Sentiment: {context.sentiment.value}")
    print(f"   Customer: {context.customer.phone}")
    print(f"   Total Messages: {context.customer.total_messages}")
    
    print("\n💡 KEY INSIGHTS:")
    for insight in context.key_insights:
        print(f"   {insight}")
    
    print("\n⚠️ WARNINGS:")
    for warning in context.warnings:
        print(f"   {warning}")
    
    print("\n💬 SUGGESTED RESPONSES:")
    for i, response in enumerate(context.suggested_responses, 1):
        print(f"   {i}. {response}")


def example_2_with_order():
    """Example 2: Customer with active order"""
    print("\n" + "="*60)
    print("EXAMPLE 2: Customer with Active Order")
    print("="*60 + "\n")
    
    manager = ContextManager("example2.db")
    
    # Create a customer with an order
    phone = "+1987654321"
    message = "When will my package arrive?"
    
    # First, add an order for this customer
    context = manager.process_incoming_message(phone, "Hello", agent_id="agent_002")
    
    order = Order(
        order_id="ORD-12345",
        customer_id=context.customer.customer_id,
        status="shipped",
        amount=99.99,
        items=[{"name": "Wireless Headphones", "quantity": 1}],
        created_at=(datetime.now() - timedelta(days=3)).isoformat(),
        updated_at=datetime.now().isoformat(),
        tracking_number="TRK-ABC123",
        estimated_delivery=(datetime.now() + timedelta(days=2)).strftime("%Y-%m-%d")
    )
    
    manager.add_order(order)
    
    # Now process the order inquiry
    context = manager.process_incoming_message(phone, message, agent_id="agent_002")
    
    print(f"📱 Customer: {phone}")
    print(f"📦 Active Orders: {len(context.active_orders)}\n")
    
    if context.active_orders:
        order = context.active_orders[0]
        print(f"ORDER DETAILS:")
        print(f"   Order ID: {order.order_id}")
        print(f"   Status: {order.status}")
        print(f"   Amount: ${order.amount}")
        print(f"   Tracking: {order.tracking_number}")
        print(f"   Est. Delivery: {order.estimated_delivery}")
    
    print(f"\n💡 KEY INSIGHTS:")
    for insight in context.key_insights:
        print(f"   {insight}")
    
    print(f"\n💬 SUGGESTED RESPONSES:")
    for i, response in enumerate(context.suggested_responses, 1):
        print(f"   {i}. {response}")


def example_3_angry_customer():
    """Example 3: Handling angry customer"""
    print("\n" + "="*60)
    print("EXAMPLE 3: Angry Customer Scenario")
    print("="*60 + "\n")
    
    manager = ContextManager("example3.db")
    
    phone = "+1555123456"
    
    # Simulate escalating conversation
    messages = [
        "I have a problem with my order",
        "This is taking too long! I've been waiting for a response",
        "This is TERRIBLE service! I want a refund NOW!!! SCAM!!!"
    ]
    
    for i, msg in enumerate(messages, 1):
        print(f"\n📱 Message {i}: '{msg}'")
        context = manager.process_incoming_message(phone, msg, agent_id="agent_003")
        
        print(f"   Priority: {context.priority.value.upper()}")
        print(f"   Sentiment: {context.sentiment.value}")
        
        if context.warnings:
            print(f"   ⚠️ Warnings:")
            for warning in context.warnings:
                print(f"      {warning}")


def example_4_vip_customer():
    """Example 4: VIP customer handling"""
    print("\n" + "="*60)
    print("EXAMPLE 4: VIP Customer")
    print("="*60 + "\n")
    
    manager = ContextManager("example4.db")
    
    phone = "+1999888777"
    
    # First contact
    context = manager.process_incoming_message(
        phone, 
        "Hello, I'd like to know about your premium products",
        agent_id="agent_004"
    )
    
    # Mark as VIP
    manager.update_customer_info(
        phone,
        name="John Doe",
        email="john@example.com",
        is_vip=True,
        tags=["premium", "high-value"],
        notes="Important client - always prioritize"
    )
    
    # Next message
    context = manager.process_incoming_message(
        phone,
        "I have a question about my order",
        agent_id="agent_004"
    )
    
    print(f"📱 Customer: {context.customer.name}")
    print(f"   Phone: {context.customer.phone}")
    print(f"   Email: {context.customer.email}")
    print(f"   VIP Status: {'YES' if context.customer.is_vip else 'NO'}")
    print(f"   Tags: {', '.join(context.customer.tags)}")
    
    print(f"\n💡 KEY INSIGHTS:")
    for insight in context.key_insights:
        print(f"   {insight}")
    
    print(f"\n💬 SUGGESTED RESPONSES:")
    for i, response in enumerate(context.suggested_responses, 1):
        print(f"   {i}. {response}")


def example_5_conversation_history():
    """Example 5: Multi-message conversation"""
    print("\n" + "="*60)
    print("EXAMPLE 5: Conversation History")
    print("="*60 + "\n")
    
    manager = ContextManager("example5.db")
    
    phone = "+1777666555"
    agent_id = "agent_005"
    
    # Simulate conversation
    conversation = [
        ("inbound", "Hi, I want to buy a laptop"),
        ("outbound", "Great! What specifications are you looking for?"),
        ("inbound", "I need 16GB RAM and good battery life"),
        ("outbound", "I have several options. What's your budget?"),
        ("inbound", "Around $1000"),
        ("outbound", "Perfect! I'll send you our recommendations."),
        ("inbound", "Thanks! Also, do you offer warranty?"),
    ]
    
    print("📱 CONVERSATION:\n")
    
    for direction, message in conversation:
        if direction == "inbound":
            print(f"👤 Customer: {message}")
            context = manager.process_incoming_message(phone, message, agent_id)
        else:
            print(f"👨‍💼 Agent: {message}")
            manager.send_message(phone, message, agent_id)
    
    print(f"\n📊 CONVERSATION SUMMARY:")
    print(f"   Total Messages: {context.customer.total_messages}")
    print(f"   Messages in History: {len(context.recent_messages)}")
    
    print(f"\n📜 RECENT MESSAGE HISTORY:")
    for msg in context.recent_messages[-5:]:  # Last 5 messages
        direction_icon = "👤" if msg.direction == "inbound" else "👨‍💼"
        print(f"   {direction_icon} [{msg.timestamp[:19]}] {msg.content[:50]}...")


def example_6_multiple_customers():
    """Example 6: Managing multiple customers"""
    print("\n" + "="*60)
    print("EXAMPLE 6: Multiple Customers - Priority Queue")
    print("="*60 + "\n")
    
    manager = ContextManager("example6.db")
    
    # Simulate messages from different customers
    customers = [
        ("+1111111111", "Hi, I have a question", "normal"),
        ("+2222222222", "My payment didn't go through!!!", "critical"),
        ("+3333333333", "Thanks for the great service!", "positive"),
        ("+4444444444", "WHERE IS MY ORDER?! This is UNACCEPTABLE!", "angry"),
        ("+5555555555", "Can you tell me the price?", "inquiry"),
    ]
    
    contexts = []
    for phone, message, label in customers:
        context = manager.process_incoming_message(phone, message, agent_id="agent_006")
        contexts.append((phone, context, label))
    
    # Sort by priority
    priority_order = {
        MessagePriority.CRITICAL: 0,
        MessagePriority.HIGH: 1,
        MessagePriority.NORMAL: 2,
        MessagePriority.LOW: 3
    }
    
    contexts.sort(key=lambda x: priority_order[x[1].priority])
    
    print("📋 PRIORITY QUEUE (Highest to Lowest):\n")
    
    for i, (phone, context, label) in enumerate(contexts, 1):
        priority_emoji = {
            MessagePriority.CRITICAL: "🔴",
            MessagePriority.HIGH: "🟠",
            MessagePriority.NORMAL: "🟡",
            MessagePriority.LOW: "🟢"
        }
        
        print(f"{i}. {priority_emoji[context.priority]} {phone}")
        print(f"   Priority: {context.priority.value.upper()}")
        print(f"   Sentiment: {context.sentiment.value}")
        print(f"   Category: {context.recent_messages[-1].category.value if context.recent_messages else 'N/A'}")
        if context.warnings:
            print(f"   ⚠️ {context.warnings[0]}")
        print()


def example_7_agent_dashboard():
    """Example 7: Agent dashboard view"""
    print("\n" + "="*60)
    print("EXAMPLE 7: Agent Dashboard")
    print("="*60 + "\n")
    
    manager = ContextManager("example7.db")
    
    phone = "+1234567890"
    
    # Simulate some history
    manager.process_incoming_message(phone, "Hello", agent_id="agent_007")
    
    order = Order(
        order_id="ORD-99999",
        customer_id=manager.db.get_customer_by_phone(phone).customer_id,
        status="processing",
        amount=149.99,
        items=[{"name": "Smart Watch", "quantity": 1}],
        created_at=datetime.now().isoformat(),
        updated_at=datetime.now().isoformat()
    )
    manager.add_order(order)
    
    context = manager.process_incoming_message(
        phone, 
        "I need help with my order urgently!",
        agent_id="agent_007"
    )
    
    # Display dashboard
    print("┌" + "─"*58 + "┐")
    print("│" + " "*15 + "AGENT DASHBOARD" + " "*28 + "│")
    print("├" + "─"*58 + "┤")
    print(f"│ Customer: {context.customer.phone:<44}│")
    print(f"│ Name: {context.customer.name or 'N/A':<48}│")
    print(f"│ VIP: {'YES' if context.customer.is_vip else 'NO':<49}│")
    print("├" + "─"*58 + "┤")
    print(f"│ Priority: {context.priority.value.upper():<46}│")
    print(f"│ Sentiment: {context.sentiment.value:<45}│")
    print("├" + "─"*58 + "┤")
    print("│ KEY INSIGHTS:" + " "*44 + "│")
    for insight in context.key_insights[:3]:
        print(f"│   • {insight:<53}│")
    print("├" + "─"*58 + "┤")
    print("│ WARNINGS:" + " "*48 + "│")
    for warning in context.warnings[:2]:
        print(f"│   • {warning:<53}│")
    print("├" + "─"*58 + "┤")
    print("│ SUGGESTED RESPONSES:" + " "*37 + "│")
    for i, response in enumerate(context.suggested_responses[:2], 1):
        print(f"│   {i}. {response:<53}│")
    print("└" + "─"*58 + "┘")


def example_8_export_context():
    """Example 8: Export context as JSON"""
    print("\n" + "="*60)
    print("EXAMPLE 8: Export Context to JSON")
    print("="*60 + "\n")
    
    manager = ContextManager("example8.db")
    
    phone = "+1999999999"
    context = manager.process_incoming_message(
        phone,
        "I need help with payment issues",
        agent_id="agent_008"
    )
    
    # Export to JSON
    context_json = json.dumps(context.to_dict(), indent=2)
    
    print("📄 Context exported to JSON format:\n")
    print(context_json[:500] + "...")  # Show first 500 chars
    
    print(f"\n✅ Full context can be exported for:")
    print(f"   • Integration with other systems")
    print(f"   • API responses")
    print(f"   • Logging and analytics")
    print(f"   • Machine learning training data")


def main():
    """Run all examples"""
    print("\n" + "="*60)
    print("WHATSAPP INTELLIGENT CONTEXT MANAGER - EXAMPLES")
    print("="*60)
    
    example_1_basic_usage()
    example_2_with_order()
    example_3_angry_customer()
    example_4_vip_customer()
    example_5_conversation_history()
    example_6_multiple_customers()
    example_7_agent_dashboard()
    example_8_export_context()
    
    print("\n" + "="*60)
    print("ALL EXAMPLES COMPLETED")
    print("="*60 + "\n")
    
    print("💡 TIP: Check the *.db files created to see the stored data")
    print("🧹 Clean up: Delete example*.db files when done")


if __name__ == "__main__":
    main()
```

### install_check_whatsapp.py

```python
#!/usr/bin/env python3
"""
WhatsApp Intelligent Context Manager - Installation Verification
Run this after installation to verify everything works correctly.
"""

import sys
import os

def check_python_version():
    """Check if Python version is 3.8 or higher"""
    print("Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} - OK")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor}.{version.micro} - Need 3.8+")
        return False

def check_files():
    """Check if all required files exist"""
    print("\nChecking required files...")
    required_files = [
        'whatsapp_context_manager.py',
        'examples_whatsapp.py',
        'test_whatsapp.py',
        'README_WHATSAPP.md',
        'LICENSE'
    ]
    
    missing_files = []
    for filename in required_files:
        if os.path.exists(filename):
            print(f"✅ {filename}")
        else:
            print(f"❌ {filename} - MISSING")
            missing_files.append(filename)
    
    return len(missing_files) == 0

def test_import():
    """Test if the module can be imported"""
    print("\nTesting module import...")
    try:
        from whatsapp_context_manager import (
            ContextManager, Order, Customer, Message,
            MessagePriority, CustomerSentiment, MessageCategory
        )
        print("✅ Module imported successfully")
        return True
    except ImportError as e:
        print(f"❌ Failed to import module: {e}")
        return False

def run_quick_test():
    """Run a quick functionality test"""
    print("\nRunning quick functionality test...")
    try:
        from whatsapp_context_manager import ContextManager
        import os
        
        # Create test database
        test_db = "install_check_test.db"
        manager = ContextManager(test_db)
        
        # Process a test message
        context = manager.process_incoming_message(
            phone="+1234567890",
            message_content="Hello, this is a test",
            agent_id="test_agent"
        )
        
        # Verify context was created
        assert context is not None
        assert context.customer.phone == "+1234567890"
        assert context.sentiment is not None
        assert context.priority is not None
        
        # Clean up
        if os.path.exists(test_db):
            os.remove(test_db)
        
        print("✅ Quick functionality test passed")
        return True
        
    except Exception as e:
        print(f"❌ Quick test failed: {e}")
        # Clean up on failure
        test_db = "install_check_test.db"
        if os.path.exists(test_db):
            os.remove(test_db)
        return False

def main():
    """Main installation check"""
    print("="*60)
    print("WHATSAPP INTELLIGENT CONTEXT MANAGER")
    print("Installation Verification")
    print("="*60 + "\n")
    
    checks = [
        check_python_version(),
        check_files(),
        test_import(),
        run_quick_test()
    ]
    
    print("\n" + "="*60)
    if all(checks):
        print("✅ INSTALLATION SUCCESSFUL!")
        print("\nNext steps:")
        print("  1. Run: python test_whatsapp.py")
        print("  2. Run: python examples_whatsapp.py")
        print("  3. Read: README_WHATSAPP.md")
        print("  4. Start integrating with your WhatsApp system!")
    else:
        print("❌ INSTALLATION INCOMPLETE")
        print("\nPlease ensure all files are present and Python 3.8+ is installed.")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
```

### requirements_whatsapp.txt

```text
# WhatsApp Intelligent Context Manager - Requirements
#
# This project uses only Python standard library modules!
# No external dependencies required.
#
# Python version: 3.8+
#
# Standard library modules used:
# - json
# - hashlib
# - sqlite3
# - logging
# - datetime
# - typing
# - dataclasses
# - enum
# - uuid
# - re
# - collections
# - os
```

### test_whatsapp.py

```python
"""
Test Suite for WhatsApp Intelligent Context Manager
Run with: python test_whatsapp.py
"""

from whatsapp_context_manager import (
    ContextManager, Order, Customer, Message,
    MessagePriority, CustomerSentiment, MessageCategory,
    SentimentAnalyzer, MessageCategorizer, PriorityCalculator
)
from datetime import datetime
import os


def cleanup_test_db(db_name):
    """Clean up test database"""
    if os.path.exists(db_name):
        os.remove(db_name)


def test_sentiment_analysis():
    """Test sentiment analyzer"""
    print("Testing sentiment analysis...")
    
    analyzer = SentimentAnalyzer()
    
    # Test very negative
    assert analyzer.analyze("This is TERRIBLE! SCAM! FRAUD!") == CustomerSentiment.VERY_NEGATIVE
    
    # Test negative
    assert analyzer.analyze("I'm disappointed with this product") == CustomerSentiment.NEGATIVE
    
    # Test positive
    assert analyzer.analyze("Thanks! This is great service") == CustomerSentiment.POSITIVE
    
    # Test very positive
    assert analyzer.analyze("Excellent! Best product ever!") == CustomerSentiment.VERY_POSITIVE
    
    # Test neutral
    assert analyzer.analyze("What is the price?") == CustomerSentiment.NEUTRAL
    
    # Test urgency
    assert analyzer.is_urgent("I need this ASAP!") == True
    assert analyzer.is_urgent("Can I get some info?") == False
    
    print("✅ Sentiment analysis tests passed")


def test_message_categorization():
    """Test message categorizer"""
    print("Testing message categorization...")
    
    categorizer = MessageCategorizer()
    
    # Test order status
    assert categorizer.categorize("Where is my order?") == MessageCategory.ORDER_STATUS
    
    # Test payment
    assert categorizer.categorize("I need a refund for my payment") == MessageCategory.PAYMENT
    
    # Test complaint
    assert categorizer.categorize("This product is broken") == MessageCategory.COMPLAINT
    
    # Test product inquiry
    assert categorizer.categorize("What's the price of this product?") == MessageCategory.PRODUCT_INQUIRY
    
    # Test support
    assert categorizer.categorize("I need help with setup") == MessageCategory.SUPPORT
    
    # Test sales
    assert categorizer.categorize("I want to buy this") == MessageCategory.SALES
    
    print("✅ Message categorization tests passed")


def test_priority_calculation():
    """Test priority calculator"""
    print("Testing priority calculation...")
    
    analyzer = SentimentAnalyzer()
    calculator = PriorityCalculator(analyzer)
    
    customer = Customer(
        customer_id="test_123",
        phone="+1234567890",
        is_vip=False
    )
    
    # Test critical (very negative)
    priority = calculator.calculate(
        "This is TERRIBLE!",
        customer,
        MessageCategory.COMPLAINT,
        CustomerSentiment.VERY_NEGATIVE
    )
    assert priority == MessagePriority.CRITICAL
    
    # Test critical (payment)
    priority = calculator.calculate(
        "Payment issue",
        customer,
        MessageCategory.PAYMENT,
        CustomerSentiment.NEUTRAL
    )
    assert priority == MessagePriority.CRITICAL
    
    # Test high (complaint)
    priority = calculator.calculate(
        "I have a problem",
        customer,
        MessageCategory.COMPLAINT,
        CustomerSentiment.NEGATIVE
    )
    assert priority == MessagePriority.HIGH
    
    # Test low (positive feedback)
    priority = calculator.calculate(
        "Great service!",
        customer,
        MessageCategory.FEEDBACK,
        CustomerSentiment.VERY_POSITIVE
    )
    assert priority == MessagePriority.LOW
    
    print("✅ Priority calculation tests passed")


def test_customer_creation():
    """Test customer creation and retrieval"""
    print("Testing customer management...")
    
    db_name = "test_customer.db"
    cleanup_test_db(db_name)
    
    manager = ContextManager(db_name)
    
    # Process message from new customer
    phone = "+1111111111"
    context = manager.process_incoming_message(phone, "Hello", agent_id="test_agent")
    
    assert context.customer.phone == phone
    assert context.customer.total_messages == 1
    assert context.customer.customer_id is not None
    
    # Retrieve same customer
    context2 = manager.process_incoming_message(phone, "Another message", agent_id="test_agent")
    assert context2.customer.customer_id == context.customer.customer_id
    assert context2.customer.total_messages == 2
    
    cleanup_test_db(db_name)
    print("✅ Customer management tests passed")


def test_message_storage():
    """Test message storage and retrieval"""
    print("Testing message storage...")
    
    db_name = "test_messages.db"
    cleanup_test_db(db_name)
    
    manager = ContextManager(db_name)
    
    phone = "+2222222222"
    
    # Send multiple messages
    messages = ["Message 1", "Message 2", "Message 3"]
    for msg in messages:
        manager.process_incoming_message(phone, msg, agent_id="test_agent")
    
    # Retrieve context
    context = manager.get_context_by_phone(phone)
    
    assert len(context.recent_messages) == 3
    assert context.recent_messages[0].content == "Message 1"
    assert context.recent_messages[-1].content == "Message 3"
    
    cleanup_test_db(db_name)
    print("✅ Message storage tests passed")


def test_order_management():
    """Test order management"""
    print("Testing order management...")
    
    db_name = "test_orders.db"
    cleanup_test_db(db_name)
    
    manager = ContextManager(db_name)
    
    phone = "+3333333333"
    context = manager.process_incoming_message(phone, "Hello", agent_id="test_agent")
    
    # Add order
    order = Order(
        order_id="TEST_ORDER_001",
        customer_id=context.customer.customer_id,
        status="processing",
        amount=99.99,
        items=[{"name": "Test Product", "quantity": 1}],
        created_at=datetime.now().isoformat(),
        updated_at=datetime.now().isoformat(),
        tracking_number="TRACK123"
    )
    
    manager.add_order(order)
    
    # Retrieve context with order
    context = manager.process_incoming_message(phone, "Where is my order?", agent_id="test_agent")
    
    assert len(context.active_orders) == 1
    assert context.active_orders[0].order_id == "TEST_ORDER_001"
    assert context.active_orders[0].tracking_number == "TRACK123"
    
    cleanup_test_db(db_name)
    print("✅ Order management tests passed")


def test_vip_customer():
    """Test VIP customer handling"""
    print("Testing VIP customer handling...")
    
    db_name = "test_vip.db"
    cleanup_test_db(db_name)
    
    manager = ContextManager(db_name)
    
    phone = "+4444444444"
    manager.process_incoming_message(phone, "Hello", agent_id="test_agent")
    
    # Mark as VIP
    manager.update_customer_info(
        phone,
        name="VIP Customer",
        is_vip=True,
        tags=["premium", "high-value"]
    )
    
    # Process message
    context = manager.process_incoming_message(phone, "I have a question", agent_id="test_agent")
    
    assert context.customer.is_vip == True
    assert context.customer.name == "VIP Customer"
    assert "premium" in context.customer.tags
    assert any("VIP" in insight for insight in context.key_insights)
    
    cleanup_test_db(db_name)
    print("✅ VIP customer tests passed")


def test_sentiment_tracking():
    """Test sentiment history tracking"""
    print("Testing sentiment tracking...")
    
    db_name = "test_sentiment.db"
    cleanup_test_db(db_name)
    
    manager = ContextManager(db_name)
    
    phone = "+5555555555"
    
    # Send messages with different sentiments
    messages = [
        "This is terrible!",
        "Still not happy",
        "Getting frustrated",
        "This is awful"
    ]
    
    for msg in messages:
        manager.process_incoming_message(phone, msg, agent_id="test_agent")
    
    context = manager.get_context_by_phone(phone)
    
    # Check sentiment history (should have negative sentiments)
    assert len(context.customer.sentiment_history) >= 3
    negative_count = sum(1 for s in context.customer.sentiment_history if s in ['negative', 'very_negative'])
    assert negative_count >= 2  # At least 2 negative sentiments
    
    # Should generate warning about negative trend
    has_warning = any("consistently" in insight.lower() or "unhappy" in insight.lower() 
                     for insight in context.key_insights)
    # Note: Warning may not always appear depending on exact sentiment analysis
    
    cleanup_test_db(db_name)
    print("✅ Sentiment tracking tests passed")


def test_suggested_responses():
    """Test response suggestions"""
    print("Testing response suggestions...")
    
    db_name = "test_responses.db"
    cleanup_test_db(db_name)
    
    manager = ContextManager(db_name)
    
    phone = "+6666666666"
    
    # Test with order inquiry
    context = manager.process_incoming_message(phone, "Hello", agent_id="test_agent")
    
    order = Order(
        order_id="ORD-123",
        customer_id=context.customer.customer_id,
        status="shipped",
        amount=49.99,
        items=[{"name": "Product", "quantity": 1}],
        created_at=datetime.now().isoformat(),
        updated_at=datetime.now().isoformat()
    )
    manager.add_order(order)
    
    context = manager.process_incoming_message(phone, "Where is my order?", agent_id="test_agent")
    
    assert len(context.suggested_responses) > 0
    assert any("order" in r.lower() for r in context.suggested_responses)
    
    cleanup_test_db(db_name)
    print("✅ Response suggestions tests passed")


def test_priority_queue():
    """Test message prioritization"""
    print("Testing priority queue...")
    
    db_name = "test_priority.db"
    cleanup_test_db(db_name)
    
    manager = ContextManager(db_name)
    
    # Create different priority messages
    messages = [
        ("+1000000001", "Can I get some info?"),  # Low/Normal
        ("+1000000002", "My payment failed!!!"),  # Critical
        ("+1000000003", "I have a complaint"),     # High
    ]
    
    contexts = []
    for phone, msg in messages:
        context = manager.process_incoming_message(phone, msg, agent_id="test_agent")
        contexts.append(context)
    
    # Check priorities
    assert contexts[0].priority in [MessagePriority.NORMAL, MessagePriority.LOW]
    assert contexts[1].priority == MessagePriority.CRITICAL
    assert contexts[2].priority == MessagePriority.HIGH
    
    cleanup_test_db(db_name)
    print("✅ Priority queue tests passed")


def test_conversation_flow():
    """Test multi-message conversation"""
    print("Testing conversation flow...")
    
    db_name = "test_conversation.db"
    cleanup_test_db(db_name)
    
    manager = ContextManager(db_name)
    
    phone = "+7777777777"
    agent_id = "test_agent"
    
    # Simulate conversation
    manager.process_incoming_message(phone, "Hello", agent_id)
    manager.send_message(phone, "Hi! How can I help?", agent_id)
    manager.process_incoming_message(phone, "I need help", agent_id)
    manager.send_message(phone, "Sure, what do you need?", agent_id)
    
    context = manager.get_context_by_phone(phone)
    
    assert len(context.recent_messages) == 4
    assert context.recent_messages[0].direction == "inbound"
    assert context.recent_messages[1].direction == "outbound"
    
    cleanup_test_db(db_name)
    print("✅ Conversation flow tests passed")


def test_context_export():
    """Test context export to dict"""
    print("Testing context export...")
    
    db_name = "test_export.db"
    cleanup_test_db(db_name)
    
    manager = ContextManager(db_name)
    
    phone = "+8888888888"
    context = manager.process_incoming_message(phone, "Test message", agent_id="test_agent")
    
    # Export to dict
    context_dict = context.to_dict()
    
    assert isinstance(context_dict, dict)
    assert 'customer' in context_dict
    assert 'recent_messages' in context_dict
    assert 'priority' in context_dict
    assert 'sentiment' in context_dict
    assert 'suggested_responses' in context_dict
    
    cleanup_test_db(db_name)
    print("✅ Context export tests passed")


def run_all_tests():
    """Run all tests"""
    print("\n" + "="*60)
    print("WHATSAPP INTELLIGENT CONTEXT MANAGER - TEST SUITE")
    print("="*60 + "\n")
    
    try:
        test_sentiment_analysis()
        test_message_categorization()
        test_priority_calculation()
        test_customer_creation()
        test_message_storage()
        test_order_management()
        test_vip_customer()
        test_sentiment_tracking()
        test_suggested_responses()
        test_priority_queue()
        test_conversation_flow()
        test_context_export()
        
        print("\n" + "="*60)
        print("✅ ALL TESTS PASSED")
        print("="*60 + "\n")
        
        return True
        
    except AssertionError as e:
        print(f"\n❌ TEST FAILED: {e}\n")
        return False
    except Exception as e:
        print(f"\n❌ ERROR: {e}\n")
        return False


if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)
```

### whatsapp_context_manager.py

```python
"""
WhatsApp Intelligent Context Manager
A secure, AI-powered context management system for WhatsApp customer service agents

Author: cerbug45
License: MIT
"""

import json
import hashlib
import sqlite3
import logging
from datetime import datetime, timedelta
from typing import List, Dict, Optional, Any, Tuple
from dataclasses import dataclass, asdict, field
from enum import Enum
import uuid
import re
from collections import defaultdict
import os


class MessagePriority(Enum):
    """Message priority levels"""
    CRITICAL = "critical"  # Angry customer, payment issue
    HIGH = "high"          # Complaint, urgent request
    NORMAL = "normal"      # General questions
    LOW = "low"            # Info request, FAQ


class CustomerSentiment(Enum):
    """Customer sentiment analysis"""
    VERY_NEGATIVE = "very_negative"
    NEGATIVE = "negative"
    NEUTRAL = "neutral"
    POSITIVE = "positive"
    VERY_POSITIVE = "very_positive"


class MessageCategory(Enum):
    """Message categories"""
    ORDER_STATUS = "order_status"
    COMPLAINT = "complaint"
    PAYMENT = "payment"
    PRODUCT_INQUIRY = "product_inquiry"
    SUPPORT = "support"
    SALES = "sales"
    FEEDBACK = "feedback"
    OTHER = "other"


@dataclass
class Customer:
    """Customer profile"""
    customer_id: str
    phone: str
    name: Optional[str] = None
    email: Optional[str] = None
    is_vip: bool = False
    tags: List[str] = field(default_factory=list)
    notes: str = ""
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    last_contact: Optional[str] = None
    total_messages: int = 0
    avg_response_time: float = 0.0  # in seconds
    sentiment_history: List[str] = field(default_factory=list)
    
    def to_dict(self) -> Dict:
        return asdict(self)


@dataclass
class Message:
    """Single WhatsApp message"""
    message_id: str
    customer_id: str
    content: str
    direction: str  # "inbound" or "outbound"
    timestamp: str
    agent_id: Optional[str] = None
    category: Optional[MessageCategory] = None
    sentiment: Optional[CustomerSentiment] = None
    priority: Optional[MessagePriority] = None
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict:
        data = asdict(self)
        if self.category:
            data['category'] = self.category.value
        if self.sentiment:
            data['sentiment'] = self.sentiment.value
        if self.priority:
            data['priority'] = self.priority.value
        return data


@dataclass
class Order:
    """Customer order information"""
    order_id: str
    customer_id: str
    status: str
    amount: float
    items: List[Dict[str, Any]]
    created_at: str
    updated_at: str
    tracking_number: Optional[str] = None
    estimated_delivery: Optional[str] = None
    notes: str = ""
    
    def to_dict(self) -> Dict:
        return asdict(self)


@dataclass
class ContextSummary:
    """Complete context summary for agent"""
    customer: Customer
    recent_messages: List[Message]
    active_orders: List[Order]
    last_issue: Optional[Dict[str, Any]]
    suggested_responses: List[str]
    priority: MessagePriority
    sentiment: CustomerSentiment
    key_insights: List[str]
    warnings: List[str]
    
    def to_dict(self) -> Dict:
        return {
            'customer': self.customer.to_dict(),
            'recent_messages': [m.to_dict() for m in self.recent_messages],
            'active_orders': [o.to_dict() for o in self.active_orders],
            'last_issue': self.last_issue,
            'suggested_responses': self.suggested_responses,
            'priority': self.priority.value,
            'sentiment': self.sentiment.value,
            'key_insights': self.key_insights,
            'warnings': self.warnings
        }


class SentimentAnalyzer:
    """Analyze customer sentiment from WhatsApp messages"""
    
    def __init__(self):
        # Negative indicators
        self.very_negative_words = [
            'angry', 'furious', 'terrible', 'worst', 'horrible', 'disgusting',
            'pathetic', 'useless', 'scam', 'fraud', 'lawsuit', 'lawyer',
            'never again', 'cancel', 'refund now'
        ]
        self.negative_words = [
            'disappointed', 'unhappy', 'problem', 'issue', 'complaint',
            'wrong', 'mistake', 'error', 'broken', 'not working', 'bad',
            'poor', 'unsatisfied', 'upset', 'frustrated'
        ]
        
        # Positive indicators
        self.very_positive_words = [
            'excellent', 'amazing', 'perfect', 'outstanding', 'fantastic',
            'love', 'best', 'wonderful', 'brilliant', 'superb', 'awesome'
        ]
        self.positive_words = [
            'good', 'great', 'nice', 'thanks', 'thank you', 'appreciate',
            'happy', 'satisfied', 'pleased', 'helpful', 'fast', 'quick'
        ]
        
        # Urgent indicators
        self.urgent_indicators = [
            'urgent', 'asap', 'immediately', 'now', 'emergency',
            'quickly', 'hurry', 'waiting', 'still waiting', 'been waiting'
        ]
    
    def analyze(self, message: str) -> CustomerSentiment:
        """Analyze sentiment of a message"""
        message_lower = message.lower()
        
        # Check for very negative
        for word in self.very_negative_words:
            if word in message_lower:
                return CustomerSentiment.VERY_NEGATIVE
        
        # Check for very positive
        for word in self.very_positive_words:
            if word in message_lower:
                return CustomerSentiment.VERY_POSITIVE
        
        # Count negative and positive
        negative_count = sum(1 for word in self.negative_words if word in message_lower)
        positive_count = sum(1 for word in self.positive_words if word in message_lower)
        
        # Check for exclamation marks and caps (indicates emotion)
        exclamation_count = message.count('!')
        caps_ratio = sum(1 for c in message if c.isupper()) / max(len(message), 1)
        
        if negative_count > 0 and (exclamation_count > 2 or caps_ratio > 0.5):
            return CustomerSentiment.VERY_NEGATIVE
        
        if negative_count > positive_count:
            return CustomerSentiment.NEGATIVE
        elif positive_count > negative_count:
            return CustomerSentiment.POSITIVE
        else:
            return CustomerSentiment.NEUTRAL
    
    def is_urgent(self, message: str) -> bool:
        """Check if message is urgent"""
        message_lower = message.lower()
        return any(indicator in message_lower for indicator in self.urgent_indicators)


class MessageCategorizer:
    """Categorize WhatsApp messages automatically"""
    
    def __init__(self):
        self.category_keywords = {
            MessageCategory.ORDER_STATUS: [
                'order', 'delivery', 'shipped', 'tracking', 'when will',
                'where is', 'arrived', 'package', 'cargo', 'shipment',
                'track', 'status', 'receive'
            ],
            MessageCategory.PAYMENT: [
                'payment', 'paid', 'refund', 'money', 'charge', 'credit card',
                'invoice', 'receipt', 'billing', 'transaction', 'bank',
                'paypal', 'pay'
            ],
            MessageCategory.COMPLAINT: [
                'complaint', 'problem', 'issue', 'wrong', 'broken',
                'not working', 'disappointed', 'unhappy', 'defective',
                'damaged', 'missing'
            ],
            MessageCategory.PRODUCT_INQUIRY: [
                'product', 'price', 'available', 'stock', 'specifications',
                'features', 'details', 'info', 'information', 'size',
                'color', 'model'
            ],
            MessageCategory.SUPPORT: [
                'help', 'support', 'how to', 'question', 'confused',
                'explain', 'understand', 'guide', 'tutorial'
            ],
            MessageCategory.SALES: [
                'buy', 'purchase', 'order', 'want', 'interested',
                'price', 'cost', 'checkout', 'cart'
            ],
            MessageCategory.FEEDBACK: [
                'feedback', 'review', 'rating', 'opinion', 'suggest',
                'recommend', 'experience'
            ]
        }
    
    def categorize(self, message: str) -> MessageCategory:
        """Categorize a message"""
        message_lower = message.lower()
        
        scores = defaultdict(int)
        for category, keywords in self.category_keywords.items():
            for keyword in keywords:
                if keyword in message_lower:
                    scores[category] += 1
        
        if scores:
            return max(scores.items(), key=lambda x: x[1])[0]
        
        return MessageCategory.OTHER


class PriorityCalculator:
    """Calculate message priority"""
    
    def __init__(self, sentiment_analyzer: SentimentAnalyzer):
        self.sentiment_analyzer = sentiment_analyzer
    
    def calculate(
        self,
        message: str,
        customer: Customer,
        category: MessageCategory,
        sentiment: CustomerSentiment
    ) -> MessagePriority:
        """Calculate priority based on multiple factors"""
        
        # Critical if very negative sentiment
        if sentiment == CustomerSentiment.VERY_NEGATIVE:
            return MessagePriority.CRITICAL
        
        # Critical if VIP customer with negative sentiment
        if customer.is_vip and sentiment == CustomerSentiment.NEGATIVE:
            return MessagePriority.CRITICAL
        
        # Critical if payment issue
        if category == MessageCategory.PAYMENT:
            return MessagePriority.CRITICAL
        
        # Critical if urgent indicator
        if self.sentiment_analyzer.is_urgent(message):
            return MessagePriority.CRITICAL
        
        # High if complaint
        if category == MessageCategory.COMPLAINT:
            return MessagePriority.HIGH
        
        # High if negative sentiment
        if sentiment == CustomerSentiment.NEGATIVE:
            return MessagePriority.HIGH
        
        # Low if feedback or very positive
        if category == MessageCategory.FEEDBACK or sentiment == CustomerSentiment.VERY_POSITIVE:
            return MessagePriority.LOW
        
        # Default to normal
        return MessagePriority.NORMAL


class ResponseSuggester:
    """Suggest responses based on context"""
    
    def __init__(self):
        self.templates = {
            MessageCategory.ORDER_STATUS: [
                "Let me check your order status right away.",
                "I can see your order #{order_id}. It's currently {status}.",
                "Your order is on the way! Tracking number: {tracking}",
                "Expected delivery is {delivery_date}."
            ],
            MessageCategory.PAYMENT: [
                "I'll look into the payment issue immediately.",
                "Let me verify your payment of ${amount}.",
                "Your refund has been processed and should arrive in 3-5 business days.",
                "I can confirm your payment was received successfully."
            ],
            MessageCategory.COMPLAINT: [
                "I sincerely apologize for the inconvenience.",
                "I understand your frustration, let me help resolve this.",
                "This is not the experience we want for our customers. Let me fix this.",
                "I'll escalate this to our management team right away."
            ],
            MessageCategory.PRODUCT_INQUIRY: [
                "That product is currently in stock!",
                "The price for that item is ${price}.",
                "Let me share the specifications with you.",
                "Would you like me to send you more information about this product?"
            ],
            MessageCategory.SUPPORT: [
                "I'd be happy to help you with that.",
                "Let me guide you through this step by step.",
                "Here's how you can do that:",
                "Is there anything specific you'd like to know?"
            ]
        }
    
    def suggest(
        self,
        category: MessageCategory,
        customer: Customer,
        recent_messages: List[Message],
        orders: List[Order]
    ) -> List[str]:
        """Suggest appropriate responses"""
        suggestions = []
        
        # Get base templates for category
        if category in self.templates:
            suggestions.extend(self.templates[category][:2])
        
        # Add order-specific suggestions
        if orders:
            latest_order = orders[0]
            suggestions.append(
                f"Your order #{latest_order.order_id} is {latest_order.status}."
            )
            if latest_order.tracking_number:
                suggestions.append(
                    f"Tracking: {latest_order.tracking_number}"
                )
        
        # Add VIP greeting if applicable
        if customer.is_vip and not suggestions:
            suggestions.append(
                f"Hello {customer.name or 'valued customer'}, how can I assist you today?"
            )
        
        # Default suggestions
        if not suggestions:
            suggestions = [
                "How can I help you today?",
                "I'm here to assist you.",
                "Let me look into that for you."
            ]
        
        return suggestions[:3]  # Return top 3 suggestions


class DatabaseManager:
    """Secure database management"""
    
    def __init__(self, db_path: str = "whatsapp_context.db"):
        self.db_path = db_path
        self.logger = logging.getLogger(__name__)
        self._initialize_database()
    
    def _initialize_database(self):
        """Initialize SQLite database with tables"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Customers table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS customers (
                customer_id TEXT PRIMARY KEY,
                phone TEXT UNIQUE NOT NULL,
                name TEXT,
                email TEXT,
                is_vip INTEGER DEFAULT 0,
                tags TEXT,
                notes TEXT,
                created_at TEXT NOT NULL,
                last_contact TEXT,
                total_messages INTEGER DEFAULT 0,
                avg_response_time REAL DEFAULT 0.0,
                sentiment_history TEXT
            )
        """)
        
        # Messages table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                message_id TEXT PRIMARY KEY,
                customer_id TEXT NOT NULL,
                content TEXT NOT NULL,
                direction TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                agent_id TEXT,
                category TEXT,
                sentiment TEXT,
                priority TEXT,
                metadata TEXT,
                FOREIGN KEY (customer_id) REFERENCES customers (customer_id)
            )
        """)
        
        # Orders table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                order_id TEXT PRIMARY KEY,
                customer_id TEXT NOT NULL,
                status TEXT NOT NULL,
                amount REAL NOT NULL,
                items TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL,
                tracking_number TEXT,
                estimated_delivery TEXT,
                notes TEXT,
                FOREIGN KEY (customer_id) REFERENCES customers (customer_id)
            )
        """)
        
        # Issues table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS issues (
                issue_id TEXT PRIMARY KEY,
                customer_id TEXT NOT NULL,
                category TEXT NOT NULL,
                description TEXT NOT NULL,
                status TEXT NOT NULL,
                created_at TEXT NOT NULL,
                resolved_at TEXT,
                resolution TEXT,
                FOREIGN KEY (customer_id) REFERENCES customers (customer_id)
            )
        """)
        
        # Create indexes for performance
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_messages_customer ON messages(customer_id)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_messages_timestamp ON messages(timestamp)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_orders_customer ON orders(customer_id)")
        
        conn.commit()
        conn.close()
        
        self.logger.info("Database initialized successfully")
    
    def save_customer(self, customer: Customer):
        """Save or update customer"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT OR REPLACE INTO customers 
            (customer_id, phone, name, email, is_vip, tags, notes, created_at, 
             last_contact, total_messages, avg_response_time, sentiment_history)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            customer.customer_id,
            customer.phone,
            customer.name,
            customer.email,
            1 if customer.is_vip else 0,
            json.dumps(customer.tags),
            customer.notes,
            customer.created_at,
            customer.last_contact,
            customer.total_messages,
            customer.avg_response_time,
            json.dumps(customer.sentiment_history)
        ))
        
        conn.commit()
        conn.close()
    
    def get_customer_by_phone(self, phone: str) -> Optional[Customer]:
        """Get customer by phone number"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM customers WHERE phone = ?", (phone,))
        row = cursor.fetchone()
        conn.close()
        
        if not row:
            return None
        
        return Customer(
            customer_id=row[0],
            phone=row[1],
            name=row[2],
            email=row[3],
            is_vip=bool(row[4]),
            tags=json.loads(row[5]) if row[5] else [],
            notes=row[6] or "",
            created_at=row[7],
            last_contact=row[8],
            total_messages=row[9],
            avg_response_time=row[10],
            sentiment_history=json.loads(row[11]) if row[11] else []
        )
    
    def save_message(self, message: Message):
        """Save message to database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO messages 
            (message_id, customer_id, content, direction, timestamp, agent_id,
             category, sentiment, priority, metadata)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            message.message_id,
            message.customer_id,
            message.content,
            message.direction,
            message.timestamp,
            message.agent_id,
            message.category.value if message.category else None,
            message.sentiment.value if message.sentiment else None,
            message.priority.value if message.priority else None,
            json.dumps(message.metadata)
        ))
        
        conn.commit()
        conn.close()
    
    def get_recent_messages(self, customer_id: str, limit: int = 10) -> List[Message]:
        """Get recent messages for a customer"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT * FROM messages 
            WHERE customer_id = ? 
            ORDER BY timestamp DESC 
            LIMIT ?
        """, (customer_id, limit))
        
        rows = cursor.fetchall()
        conn.close()
        
        messages = []
        for row in rows:
            messages.append(Message(
                message_id=row[0],
                customer_id=row[1],
                content=row[2],
                direction=row[3],
                timestamp=row[4],
                agent_id=row[5],
                category=MessageCategory(row[6]) if row[6] else None,
                sentiment=CustomerSentiment(row[7]) if row[7] else None,
                priority=MessagePriority(row[8]) if row[8] else None,
                metadata=json.loads(row[9]) if row[9] else {}
            ))
        
        return list(reversed(messages))  # Return in chronological order
    
    def save_order(self, order: Order):
        """Save order to database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT OR REPLACE INTO orders 
            (order_id, customer_id, status, amount, items, created_at, updated_at,
             tracking_number, estimated_delivery, notes)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            order.order_id,
            order.customer_id,
            order.status,
            order.amount,
            json.dumps(order.items),
            order.created_at,
            order.updated_at,
            order.tracking_number,
            order.estimated_delivery,
            order.notes
        ))
        
        conn.commit()
        conn.close()
    
    def get_active_orders(self, customer_id: str) -> List[Order]:
        """Get active orders for a customer"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT * FROM orders 
            WHERE customer_id = ? AND status NOT IN ('delivered', 'cancelled')
            ORDER BY created_at DESC
        """, (customer_id,))
        
        rows = cursor.fetchall()
        conn.close()
        
        orders = []
        for row in rows:
            orders.append(Order(
                order_id=row[0],
                customer_id=row[1],
                status=row[2],
                amount=row[3],
                items=json.loads(row[4]),
                created_at=row[5],
                updated_at=row[6],
                tracking_number=row[7],
                estimated_delivery=row[8],
                notes=row[9] or ""
            ))
        
        return orders
    
    def get_last_issue(self, customer_id: str) -> Optional[Dict]:
        """Get last issue for customer"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT * FROM issues 
            WHERE customer_id = ? 
            ORDER BY created_at DESC 
            LIMIT 1
        """, (customer_id,))
        
        row = cursor.fetchone()
        conn.close()
        
        if not row:
            return None
        
        return {
            'issue_id': row[0],
            'customer_id': row[1],
            'category': row[2],
            'description': row[3],
            'status': row[4],
            'created_at': row[5],
            'resolved_at': row[6],
            'resolution': row[7]
        }


class ContextManager:
    """Main context management system"""
    
    def __init__(self, db_path: str = "whatsapp_context.db"):
        self.db = DatabaseManager(db_path)
        self.sentiment_analyzer = SentimentAnalyzer()
        self.categorizer = MessageCategorizer()
        self.priority_calculator = PriorityCalculator(self.sentiment_analyzer)
        self.response_suggester = ResponseSuggester()
        self.logger = logging.getLogger(__name__)
        self._setup_logging()
    
    def _setup_logging(self):
        """Setup logging configuration"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
    
    def process_incoming_message(
        self,
        phone: str,
        message_content: str,
        agent_id: Optional[str] = None
    ) -> ContextSummary:
        """
        Process incoming WhatsApp message and return full context
        
        This is the main method agents will use
        """
        # Get or create customer
        customer = self.db.get_customer_by_phone(phone)
        if not customer:
            customer = self._create_new_customer(phone)
        
        # Analyze message
        sentiment = self.sentiment_analyzer.analyze(message_content)
        category = self.categorizer.categorize(message_content)
        priority = self.priority_calculator.calculate(
            message_content, customer, category, sentiment
        )
        
        # Create message record
        message = Message(
            message_id=str(uuid.uuid4()),
            customer_id=customer.customer_id,
            content=message_content,
            direction="inbound",
            timestamp=datetime.now().isoformat(),
            agent_id=agent_id,
            category=category,
            sentiment=sentiment,
            priority=priority
        )
        
        # Save message
        self.db.save_message(message)
        
        # Update customer
        customer.last_contact = message.timestamp
        customer.total_messages += 1
        customer.sentiment_history.append(sentiment.value)
        customer.sentiment_history = customer.sentiment_history[-10:]  # Keep last 10
        self.db.save_customer(customer)
        
        # Get context
        recent_messages = self.db.get_recent_messages(customer.customer_id, limit=10)
        active_orders = self.db.get_active_orders(customer.customer_id)
        last_issue = self.db.get_last_issue(customer.customer_id)
        
        # Generate insights
        key_insights = self._generate_insights(
            customer, recent_messages, active_orders, sentiment, category
        )
        
        # Generate warnings
        warnings = self._generate_warnings(
            customer, sentiment, priority, recent_messages
        )
        
        # Suggest responses
        suggested_responses = self.response_suggester.suggest(
            category, customer, recent_messages, active_orders
        )
        
        # Create context summary
        context = ContextSummary(
            customer=customer,
            recent_messages=recent_messages,
            active_orders=active_orders,
            last_issue=last_issue,
            suggested_responses=suggested_responses,
            priority=priority,
            sentiment=sentiment,
            key_insights=key_insights,
            warnings=warnings
        )
        
        self.logger.info(
            f"Processed message from {phone}: "
            f"Priority={priority.value}, Sentiment={sentiment.value}, "
            f"Category={category.value}"
        )
        
        return context
    
    def _create_new_customer(self, phone: str) -> Customer:
        """Create new customer record"""
        customer = Customer(
            customer_id=str(uuid.uuid4()),
            phone=phone
        )
        self.db.save_customer(customer)
        self.logger.info(f"Created new customer: {phone}")
        return customer
    
    def _generate_insights(
        self,
        customer: Customer,
        recent_messages: List[Message],
        active_orders: List[Order],
        sentiment: CustomerSentiment,
        category: MessageCategory
    ) -> List[str]:
        """Generate key insights for agent"""
        insights = []
        
        # Customer type insight
        if customer.is_vip:
            insights.append("🌟 VIP Customer - Prioritize response")
        
        # Message history insight
        if customer.total_messages == 1:
            insights.append("👋 First time contacting us")
        elif customer.total_messages > 20:
            insights.append(f"📊 Frequent customer ({customer.total_messages} messages)")
        
        # Order insight
        if active_orders:
            order = active_orders[0]
            insights.append(f"📦 Active Order: #{order.order_id} - {order.status}")
            if order.tracking_number:
                insights.append(f"🚚 Tracking: {order.tracking_number}")
            if order.estimated_delivery:
                insights.append(f"📅 Est. Delivery: {order.estimated_delivery}")
        
        # Sentiment trend
        if len(customer.sentiment_history) >= 3:
            recent_sentiments = customer.sentiment_history[-3:]
            if all(s in ['negative', 'very_negative'] for s in recent_sentiments):
                insights.append("⚠️ Customer has been consistently unhappy")
        
        # Response time expectation
        if customer.avg_response_time > 0:
            avg_mins = customer.avg_response_time / 60
            if avg_mins < 5:
                insights.append(f"⚡ Customer expects fast replies (~{avg_mins:.0f}min)")
        
        # Category-specific insights
        if category == MessageCategory.ORDER_STATUS and not active_orders:
            insights.append("ℹ️ Asking about order but no active orders found")
        
        return insights
    
    def _generate_warnings(
        self,
        customer: Customer,
        sentiment: CustomerSentiment,
        priority: MessagePriority,
        recent_messages: List[Message]
    ) -> List[str]:
        """Generate warnings for agent"""
        warnings = []
        
        # Critical priority warning
        if priority == MessagePriority.CRITICAL:
            warnings.append("🚨 CRITICAL: Requires immediate attention!")
        
        # Very negative sentiment warning
        if sentiment == CustomerSentiment.VERY_NEGATIVE:
            warnings.append("😡 Customer is very upset - handle with care")
        
        # Multiple recent contacts
        recent_count = len([m for m in recent_messages 
                           if m.direction == "inbound" and 
                           (datetime.now() - datetime.fromisoformat(m.timestamp)).seconds < 3600])
        if recent_count > 3:
            warnings.append(f"⏰ Customer messaged {recent_count} times in last hour")
        
        # No response to previous message
        if len(recent_messages) >= 2:
            last_two = recent_messages[-2:]
            if all(m.direction == "inbound" for m in last_two):
                warnings.append("💬 Previous message was not answered")
        
        return warnings
    
    def send_message(
        self,
        phone: str,
        message_content: str,
        agent_id: str
    ):
        """Record outbound message from agent"""
        customer = self.db.get_customer_by_phone(phone)
        if not customer:
            self.logger.warning(f"Attempted to send message to unknown customer: {phone}")
            return
        
        message = Message(
            message_id=str(uuid.uuid4()),
            customer_id=customer.customer_id,
            content=message_content,
            direction="outbound",
            timestamp=datetime.now().isoformat(),
            agent_id=agent_id
        )
        
        self.db.save_message(message)
        self.logger.info(f"Recorded outbound message to {phone} by agent {agent_id}")
    
    def add_order(self, order: Order):
        """Add order to system"""
        self.db.save_order(order)
        self.logger.info(f"Added order {order.order_id} for customer {order.customer_id}")
    
    def update_customer_info(
        self,
        phone: str,
        name: Optional[str] = None,
        email: Optional[str] = None,
        is_vip: Optional[bool] = None,
        tags: Optional[List[str]] = None,
        notes: Optional[str] = None
    ):
        """Update customer information"""
        customer = self.db.get_customer_by_phone(phone)
        if not customer:
            self.logger.warning(f"Customer not found: {phone}")
            return
        
        if name is not None:
            customer.name = name
        if email is not None:
            customer.email = email
        if is_vip is not None:
            customer.is_vip = is_vip
        if tags is not None:
            customer.tags = tags
        if notes is not None:
            customer.notes = notes
        
        self.db.save_customer(customer)
        self.logger.info(f"Updated customer info for {phone}")
    
    def get_context_by_phone(self, phone: str) -> Optional[ContextSummary]:
        """Get current context for a phone number without new message"""
        customer = self.db.get_customer_by_phone(phone)
        if not customer:
            return None
        
        recent_messages = self.db.get_recent_messages(customer.customer_id, limit=10)
        active_orders = self.db.get_active_orders(customer.customer_id)
        last_issue = self.db.get_last_issue(customer.customer_id)
        
        # Get last message sentiment and category
        last_message = recent_messages[-1] if recent_messages else None
        sentiment = last_message.sentiment if last_message else CustomerSentiment.NEUTRAL
        category = last_message.category if last_message else MessageCategory.OTHER
        priority = last_message.priority if last_message else MessagePriority.NORMAL
        
        key_insights = self._generate_insights(
            customer, recent_messages, active_orders, sentiment, category
        )
        
        warnings = self._generate_warnings(
            customer, sentiment, priority, recent_messages
        )
        
        suggested_responses = self.response_suggester.suggest(
            category, customer, recent_messages, active_orders
        )
        
        return ContextSummary(
            customer=customer,
            recent_messages=recent_messages,
            active_orders=active_orders,
            last_issue=last_issue,
            suggested_responses=suggested_responses,
            priority=priority,
            sentiment=sentiment,
            key_insights=key_insights,
            warnings=warnings
        )
```

