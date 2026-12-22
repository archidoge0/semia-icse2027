---
name: Forms
slug: forms
version: 1.0.0
description: Create, validate, and deploy forms with field types, validation patterns, conditional logic, and platform integrations.
metadata: {"clawdbot":{"emoji":"📝","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Quick Reference

| Topic | File |
|-------|------|
| Field types by use case | `types.md` |
| Platform comparisons | `platforms.md` |
| Code generation (React, Flutter) | `code.md` |
| Validation patterns | `validation.md` |
| Integrations (webhooks, CRMs) | `integrations.md` |
| Self-hosted options | `selfhosted.md` |

## User Profile

<!-- Edit to customize form suggestions -->

### Preferred Stack
<!-- react | flutter | vue | html | no-code -->

### Primary Use Case
<!-- leads | surveys | applications | feedback | registration -->

### Default Platform
<!-- google-forms | typeform | tally | heyform | code-only -->

## Data Storage

Store form definitions and templates in ~/forms/:
- templates — Reusable form definitions (JSON/YAML)
- submissions — Collected responses (if self-hosted)
- feedback — What converts well, what fails

## Core Rules

- Ask use case before suggesting fields — lead form ≠ application form
- Progressive disclosure: start minimal, reveal complexity if needed
- Mobile-first: every form must work on phone
- Never more than 7 fields for lead capture — each field drops conversion ~10%
- Multi-step > single long form for 5+ fields
- Validate on blur, not just submit — immediate feedback
- Always include: clear labels, error states, success confirmation
- GDPR checkbox mandatory for EU — link to privacy policy
- Honeypot over CAPTCHA when possible — less friction
- File uploads need type + size limits — prevent abuse
- Conditional logic syntax: `IF field=value THEN show/hide field`
- Test on real devices — emulators miss keyboard quirks

## [Additional Markdown]

### code.md

# Code Generation for Forms

## React (React Hook Form + Zod)

### Basic Setup
```tsx
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';

const schema = z.object({
  email: z.string().email('Invalid email'),
  name: z.string().min(2, 'Name too short'),
});

type FormData = z.infer<typeof schema>;

function ContactForm() {
  const { register, handleSubmit, formState: { errors } } = useForm<FormData>({
    resolver: zodResolver(schema),
  });
  
  const onSubmit = (data: FormData) => {
    // Send to API
  };
  
  return (
    <form onSubmit={handleSubmit(onSubmit)}>
      <input {...register('email')} placeholder="Email" />
      {errors.email && <span>{errors.email.message}</span>}
      
      <input {...register('name')} placeholder="Name" />
      {errors.name && <span>{errors.name.message}</span>}
      
      <button type="submit">Submit</button>
    </form>
  );
}
```

### Multi-Step Form Pattern
```tsx
const [step, setStep] = useState(1);
const methods = useForm({ mode: 'onChange' });

// Step 1
<FormProvider {...methods}>
  {step === 1 && <Step1 onNext={() => setStep(2)} />}
  {step === 2 && <Step2 onBack={() => setStep(1)} onSubmit={submit} />}
</FormProvider>

// Each step uses useFormContext()
```

### File Upload
```tsx
<input 
  type="file" 
  accept="image/*,.pdf"
  {...register('file', {
    validate: (files) => {
      if (files?.[0]?.size > 5_000_000) return 'Max 5MB';
      return true;
    }
  })} 
/>
```

## Flutter

### Basic Form
```dart
class _ContactFormState extends State<ContactForm> {
  final _formKey = GlobalKey<FormState>();
  final _emailController = TextEditingController();
  final _nameController = TextEditingController();

  @override
  Widget build(BuildContext context) {
    return Form(
      key: _formKey,
      child: Column(
        children: [
          TextFormField(
            controller: _emailController,
            decoration: InputDecoration(labelText: 'Email'),
            validator: (value) {
              if (value?.isEmpty ?? true) return 'Required';
              if (!RegExp(r'^[\w-\.]+@([\w-]+\.)+[\w-]{2,4}$').hasMatch(value!)) {
                return 'Invalid email';
              }
              return null;
            },
          ),
          TextFormField(
            controller: _nameController,
            decoration: InputDecoration(labelText: 'Name'),
            validator: (value) => value?.isEmpty ?? true ? 'Required' : null,
          ),
          ElevatedButton(
            onPressed: () {
              if (_formKey.currentState!.validate()) {
                // Submit
              }
            },
            child: Text('Submit'),
          ),
        ],
      ),
    );
  }
}
```

### With flutter_form_builder
```dart
FormBuilder(
  key: _formKey,
  child: Column(
    children: [
      FormBuilderTextField(
        name: 'email',
        validator: FormBuilderValidators.compose([
          FormBuilderValidators.required(),
          FormBuilderValidators.email(),
        ]),
      ),
      FormBuilderDropdown(
        name: 'country',
        items: countries.map((c) => DropdownMenuItem(
          value: c.code,
          child: Text(c.name),
        )).toList(),
      ),
    ],
  ),
);
```

## JSON Schema for Form Definition

```json
{
  "id": "contact-form",
  "title": "Contact Us",
  "fields": [
    {
      "name": "email",
      "type": "email",
      "label": "Email Address",
      "required": true,
      "placeholder": "you@example.com"
    },
    {
      "name": "subject",
      "type": "select",
      "label": "Subject",
      "options": ["Sales", "Support", "Partnership", "Other"],
      "required": true
    },
    {
      "name": "message",
      "type": "textarea",
      "label": "Message",
      "minLength": 20,
      "maxLength": 1000
    }
  ],
  "submit": {
    "text": "Send Message",
    "action": "POST /api/contact"
  }
}
```

## Common Patterns

### Conditional Field
```tsx
// React Hook Form
const { watch } = useForm();
const hasOther = watch('reason') === 'other';

{hasOther && (
  <input {...register('otherReason')} placeholder="Please specify" />
)}
```

### Dependent Validation
```ts
// Zod
const schema = z.object({
  password: z.string().min(8),
  confirmPassword: z.string(),
}).refine((data) => data.password === data.confirmPassword, {
  message: "Passwords don't match",
  path: ['confirmPassword'],
});
```

### Async Validation
```tsx
const checkEmail = async (email: string) => {
  const res = await fetch(`/api/check-email?email=${email}`);
  return res.ok;
};

// In Zod
email: z.string().email().refine(checkEmail, 'Email already exists'),
```

### integrations.md

# Form Integrations

## Webhooks

### Basic Webhook Setup
```json
{
  "url": "https://your-api.com/webhook/form",
  "method": "POST",
  "headers": {
    "Content-Type": "application/json",
    "X-Webhook-Secret": "your-secret"
  },
  "payload": {
    "form_id": "{{form_id}}",
    "timestamp": "{{submitted_at}}",
    "data": "{{fields}}"
  }
}
```

### Webhook Security
- Verify signature (HMAC-SHA256 of payload)
- Check timestamp (reject old requests)
- Whitelist source IPs if possible
- Use HTTPS only

### Webhook Receivers
| Service | URL Format |
|---------|------------|
| Zapier | zapier.com/hooks/catch/xxx/yyy |
| Make | hook.eu1.make.com/xxx |
| n8n | your-n8n.com/webhook/xxx |
| Pipedream | *.m.pipedream.net |

## Email Marketing

### Mailchimp
```bash
# Add to list
curl -X POST "https://usX.api.mailchimp.com/3.0/lists/{list_id}/members" \
  -H "Authorization: Bearer ${MAILCHIMP_API_KEY}" \
  -d '{"email_address":"user@example.com","status":"subscribed"}'
```

### ConvertKit
```bash
# Add subscriber + tag
curl -X POST "https://api.convertkit.com/v3/tags/{tag_id}/subscribe" \
  -d "api_secret=${CONVERTKIT_SECRET}&email=user@example.com"
```

### Brevo (Sendinblue)
```bash
curl -X POST "https://api.brevo.com/v3/contacts" \
  -H "api-key: ${BREVO_API_KEY}" \
  -d '{"email":"user@example.com","listIds":[5]}'
```

## CRM

### HubSpot
```bash
# Create contact
curl -X POST "https://api.hubapi.com/crm/v3/objects/contacts" \
  -H "Authorization: Bearer ${HUBSPOT_TOKEN}" \
  -d '{"properties":{"email":"user@example.com","firstname":"John"}}'
```

### Pipedrive
```bash
# Create person
curl -X POST "https://api.pipedrive.com/v1/persons?api_token=${PIPEDRIVE_TOKEN}" \
  -d '{"name":"John Doe","email":"user@example.com"}'
```

### Salesforce
```bash
# Create lead
curl -X POST "https://your-instance.salesforce.com/services/data/v56.0/sobjects/Lead" \
  -H "Authorization: Bearer ${SF_TOKEN}" \
  -d '{"LastName":"Doe","Email":"user@example.com","Company":"Acme"}'
```

## Databases

### Google Sheets
- Native integration in most form tools
- Webhook → Google Apps Script → Append row
- Zapier/Make as middleware

### Airtable
```bash
curl -X POST "https://api.airtable.com/v0/${BASE_ID}/${TABLE}" \
  -H "Authorization: Bearer ${AIRTABLE_TOKEN}" \
  -d '{"fields":{"Email":"user@example.com","Name":"John"}}'
```

### Notion
```bash
curl -X POST "https://api.notion.com/v1/pages" \
  -H "Authorization: Bearer ${NOTION_TOKEN}" \
  -H "Notion-Version: 2022-06-28" \
  -d '{"parent":{"database_id":"xxx"},"properties":{...}}'
```

### Supabase
```ts
const { data, error } = await supabase
  .from('submissions')
  .insert({ email, name, message });
```

## Notifications

### Slack
```bash
curl -X POST "https://hooks.slack.com/services/T.../B.../xxx" \
  -d '{"text":"New form submission from user@example.com"}'
```

### Discord
```bash
curl -X POST "${DISCORD_WEBHOOK_URL}" \
  -H "Content-Type: application/json" \
  -d '{"content":"New submission","embeds":[{"title":"Form","fields":[...]}]}'
```

### Telegram
```bash
curl "https://api.telegram.org/bot${BOT_TOKEN}/sendMessage" \
  -d "chat_id=${CHAT_ID}&text=New form: user@example.com"
```

### Email Notification
```ts
// SendGrid
const msg = {
  to: 'admin@company.com',
  from: 'forms@company.com',
  subject: 'New form submission',
  text: `Name: ${name}\nEmail: ${email}\nMessage: ${message}`,
};
await sgMail.send(msg);
```

## Payment in Forms

### Stripe Checkout
1. Create Checkout Session on form submit
2. Redirect to Stripe hosted page
3. Webhook for confirmation

### Stripe Elements (Embedded)
```tsx
<Elements stripe={stripePromise}>
  <CardElement />
  <button onClick={handlePayment}>Pay</button>
</Elements>
```

### PayPal Buttons
```tsx
<PayPalButtons
  createOrder={(data, actions) => {
    return actions.order.create({
      purchase_units: [{ amount: { value: '10.00' } }],
    });
  }}
  onApprove={(data, actions) => {
    return actions.order.capture().then(submitForm);
  }}
/>
```

### platforms.md

# Form Platforms Comparison

## No-Code Platforms

### Google Forms
- **Best for**: Quick surveys, internal use, free
- **Limitations**: Limited styling, no conditional logic branching, basic embeds
- **Integrations**: Google Sheets native, Zapier for rest
- **API**: Yes, for reading responses

### Typeform
- **Best for**: Beautiful conversational forms, high engagement
- **Limitations**: Expensive at scale, slow load times
- **Integrations**: Native to many tools, webhooks, Zapier
- **Hidden gem**: Logic jumps + calculator for quiz funnels

### Tally
- **Best for**: Notion-like experience, generous free tier
- **Limitations**: Less enterprise features
- **Integrations**: Webhooks, Notion, Slack, email

### Jotform
- **Best for**: Complex forms, PDF generation, payments
- **Limitations**: UI feels dated
- **Integrations**: 100+ native, payments built-in

### Formbricks
- **Best for**: In-app surveys, open-source option
- **Limitations**: Newer, smaller community
- **Self-host**: Yes, Docker available

## Open Source (Self-Hosted)

### HeyForm
- **Stack**: React + Node
- **Features**: Conversational forms, analytics, embeds
- **Deploy**: Docker, Railway, Zeabur
- **License**: AGPL

### OpnForm
- **Stack**: Vue + Laravel
- **Features**: No-code builder, embeds, integrations
- **Deploy**: Docker, cloud option available
- **License**: AGPL

### SurveyJS
- **Stack**: JS library (React, Vue, Angular, Knockout)
- **Features**: Embeddable builder, JSON-based, theming
- **License**: MIT for core, commercial for creator
- **Best for**: Embedding in your own app

### OhMyForm
- **Stack**: Node + Angular
- **Features**: Typeform-style, drag-drop
- **Deploy**: Docker
- **License**: MIT

## Code Libraries

### React

| Library | Use Case |
|---------|----------|
| React Hook Form + Zod | Best performance, TypeScript |
| Formik | Legacy, large forms |
| SurveyJS React | Complex surveys in-app |

### Flutter

| Library | Use Case |
|---------|----------|
| flutter_form_builder | Quick scaffolding |
| Native Form widget | Full control |
| reactive_forms | Reactive patterns |

### Vue
- VeeValidate + Yup — validation
- FormKit — full framework

### Plain HTML
- Native validation attrs (required, pattern, min, max)
- JavaScript for conditional logic

## Platform Selection Guide

| Requirement | Recommendation |
|-------------|----------------|
| Free, quick, internal | Google Forms |
| High conversion, looks good | Typeform or Tally |
| Complex logic, calculations | Typeform, Jotform, code |
| Full control, own data | HeyForm, OpnForm (self-host) |
| Embed in own app | SurveyJS |
| Research/academic | Google Forms or code |
| Payments in form | Jotform, Tally |
| Mobile app | Code (RHF, Flutter) |

### selfhosted.md

# Self-Hosted Form Solutions

## When to Self-Host

| Scenario | Self-Host? | Reason |
|----------|------------|--------|
| Internal surveys | Maybe | Depends on data sensitivity |
| Customer-facing forms | No | SaaS is easier, faster |
| Research/academic | Yes | Data control, ethics requirements |
| Healthcare/finance | Yes | Compliance (HIPAA, PCI) |
| High volume (10K+/month) | Yes | Cost savings |
| Full customization | Yes | No platform limits |

## Recommended Solutions

### HeyForm
- **Best for**: Conversational forms, simple deploy
- **Deploy**: Docker Compose
- **Requirements**: Postgres, SMTP

```yaml
# docker-compose.yml
services:
  heyform:
    image: heyform/heyform:latest
    ports:
      - "3000:3000"
    environment:
      DATABASE_URL: postgres://...
      SESSION_SECRET: your-secret
      SMTP_HOST: smtp.example.com
```

### OpnForm
- **Best for**: Typeform alternative, full featured
- **Deploy**: Docker or Laravel native
- **Requirements**: MySQL/Postgres, Redis

```yaml
services:
  opnform-api:
    image: jhumanj/opnform-api:latest
  opnform-client:
    image: jhumanj/opnform-client:latest
```

### SurveyJS (Library)
- **Best for**: Embedding in your own app
- **Deploy**: npm package in your app
- **Requirements**: None (frontend only) or your backend

```bash
npm install survey-core survey-react-ui
```

### Formbricks
- **Best for**: In-app surveys, product feedback
- **Deploy**: Docker
- **Requirements**: Postgres

```bash
docker run -d -p 3000:3000 \
  -e DATABASE_URL=postgres://... \
  formbricks/formbricks:latest
```

## Build Your Own (Code)

### Minimal Stack
- Frontend: React Hook Form or plain HTML
- Backend: API route (Next.js, Express, etc.)
- Storage: Supabase, Postgres, MongoDB
- Files: S3/R2/Supabase Storage

### Example: Next.js API Route
```ts
// pages/api/submit.ts
export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).end();
  
  const { email, name, message } = req.body;
  
  // Validate
  if (!email || !name) {
    return res.status(400).json({ error: 'Missing fields' });
  }
  
  // Store
  await db.submissions.create({ email, name, message });
  
  // Notify
  await sendEmail({ to: 'admin@co.com', subject: 'New form', body: `...` });
  
  return res.status(200).json({ success: true });
}
```

## Data Storage Patterns

### Structured (Relational)
```sql
CREATE TABLE submissions (
  id SERIAL PRIMARY KEY,
  form_id VARCHAR(50),
  data JSONB,
  submitted_at TIMESTAMP DEFAULT NOW(),
  ip_address INET,
  user_agent TEXT
);
```

### Document (MongoDB)
```js
{
  formId: "contact-form",
  fields: {
    email: "user@example.com",
    name: "John",
    message: "Hello..."
  },
  metadata: {
    submittedAt: ISODate("..."),
    ip: "1.2.3.4",
    source: "homepage"
  }
}
```

## Security Checklist

- [ ] HTTPS only
- [ ] Rate limiting (100/hour/IP typical)
- [ ] CSRF protection (token or SameSite cookies)
- [ ] Input sanitization
- [ ] File upload scanning
- [ ] Admin auth for viewing submissions
- [ ] Encrypted at rest
- [ ] Regular backups
- [ ] Audit logging

## Compliance

### GDPR
- Consent checkbox required
- Right to deletion (API or admin UI)
- Data export capability
- Privacy policy link
- Cookie consent if tracking

### HIPAA (Healthcare)
- Business Associate Agreement with hosting
- Encryption in transit and at rest
- Access logging
- No PHI in URLs or logs

### SOC 2
- Access controls documented
- Incident response plan
- Regular security reviews

### types.md

# Form Types by Use Case

## Lead Generation

### Minimal (2-3 fields)
- Name, Email — highest conversion
- Add Phone only if sales will call
- Never ask company size on first touch

### Quiz Funnel (5-8 steps)
- Single question per screen
- Progress indicator essential
- Result at end increases completion
- Capture email BEFORE showing results

### Event Registration
- Name, Email, Company
- Session/time selection (if multi-track)
- Dietary restrictions (if food)
- Calendar invite on submit

## Applications (Job/Program)

### Short Application
- Contact info, Resume upload
- 1-2 screening questions
- LinkedIn URL optional
- Cover letter = lower completion

### Long Application
- Multi-step mandatory
- Save progress (session storage minimum)
- Required vs optional clearly marked
- "Time estimate: 10 min" sets expectations

## Surveys & Feedback

### NPS (Net Promoter Score)
- Single question: 0-10 scale
- Follow-up text: "What's the main reason?"
- Keep under 30 seconds

### CSAT (Customer Satisfaction)
- 5-star or 5-point scale
- Specific touchpoint (support ticket, delivery)
- Open comment optional

### Exit Interview
- Rating scales for key areas
- Open text for details
- Anonymous option increases honesty

## Research/Academic

### Validated Instruments
- PHQ-9, GAD-7 — use exact wording
- SUS (System Usability Scale)
- Likert scales: maintain consistency (all 5-point or all 7-point)

### Longitudinal
- Pre/Post/Follow-up structure
- Unique participant ID linking
- Timestamp every submission

## HR/Internal

### Onboarding
- Emergency contact, banking, tax info
- Equipment requests
- Policy acknowledgments (with date)

### Performance Review
- Self-assessment section
- Manager assessment section
- Goal tracking year-over-year

### 360 Feedback
- Anonymous from peers
- Named from direct reports (optional)
- Aggregate before showing to subject

## Field Type Recommendations

| Data Type | Field Type | Notes |
|-----------|------------|-------|
| Name | Text | Don't split first/last for most cases |
| Email | Email input | Built-in validation |
| Phone | Tel input | With country picker for international |
| Date | Date picker | Native on mobile, custom on desktop |
| Choice (few) | Radio buttons | 2-5 options |
| Choice (many) | Dropdown | 6+ options |
| Multiple select | Checkboxes | Order matters for bias |
| Long text | Textarea | Character limit visible |
| Rating | Stars or scale | 5 is standard, 10 for NPS |
| File | File upload | Accept types, max size |
| Signature | Canvas draw | For legal docs |
| Location | Autocomplete | Google Places or similar |

### validation.md

# Form Validation Patterns

## Built-in Browser Validation

| Attribute | Purpose | Example |
|-----------|---------|---------|
| `required` | Field must have value | `<input required>` |
| `type="email"` | Email format | `<input type="email">` |
| `type="url"` | URL format | `<input type="url">` |
| `type="tel"` | Phone (no format) | `<input type="tel">` |
| `minlength` / `maxlength` | Text length | `<input minlength="2" maxlength="50">` |
| `min` / `max` | Number range | `<input type="number" min="1" max="100">` |
| `pattern` | Regex pattern | `<input pattern="[A-Za-z]{3}">` |
| `accept` | File types | `<input type="file" accept=".pdf,image/*">` |

## Common Validation Rules

### Email
- Basic: `/.+@.+\..+/`
- Strict: `/^[\w-\.]+@([\w-]+\.)+[\w-]{2,}$/`
- Consider: `+` aliases (user+tag@gmail.com)

### Phone (International)
- Allow: digits, spaces, dashes, parentheses, plus
- Pattern: `/^\+?[\d\s\-()]{7,20}$/`
- Best: Use library (libphonenumber)

### Password Strength
```regex
// At least 8 chars, 1 upper, 1 lower, 1 number
/^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,}$/

// Add special char
/^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&]).{8,}$/
```

### URL
- Pattern: `/^https?:\/\/.+\..+/`
- Or use URL constructor with try/catch

### Credit Card
- Luhn algorithm for checksum
- Pattern for format: `/^\d{4}[\s-]?\d{4}[\s-]?\d{4}[\s-]?\d{4}$/`

## Country-Specific Patterns

### Spain
| Document | Pattern | Notes |
|----------|---------|-------|
| DNI | `\d{8}[A-Z]` | 8 digits + letter |
| NIE | `[XYZ]\d{7}[A-Z]` | X/Y/Z + 7 digits + letter |
| CIF | `[A-Z]\d{7}[A-Z0-9]` | Company ID |
| IBAN (ES) | `ES\d{22}` | ES + 22 digits |

### US
| Document | Pattern | Notes |
|----------|---------|-------|
| SSN | `\d{3}-\d{2}-\d{4}` | xxx-xx-xxxx |
| ZIP | `\d{5}(-\d{4})?` | 5 or 9 digits |
| Phone | `\(\d{3}\) \d{3}-\d{4}` | (xxx) xxx-xxxx |

## Validation UX Best Practices

### When to Validate
| Event | Use For |
|-------|---------|
| `onBlur` | Most fields — validate when user leaves |
| `onChange` | Real-time (password strength meter) |
| `onSubmit` | Final validation, catch-all |

### Error Display
- Show errors near the field, not just top of form
- Use red color + icon for accessibility
- Clear error when user starts fixing

### Inline Feedback
```tsx
// Good: Progressive feedback
const [strength, setStrength] = useState('weak');

<input onChange={e => setStrength(calcStrength(e.target.value))} />
<meter value={strengthScore} max="4" />
<span>{strength}</span>
```

## Server-Side Validation (Critical)

**Never trust client-side validation alone.**

### Common Server Checks
- All required fields present
- Types match expected (number is number)
- Lengths within limits
- Foreign keys exist (country code valid)
- Permissions (can this user submit this?)
- Rate limiting (prevent spam)
- File validation (actual type, not just extension)

### Sanitization
- Trim whitespace
- Normalize unicode
- Escape HTML if storing raw
- Strip/reject script tags

## Async Validation Examples

### Email Availability
```ts
// Debounce to avoid spam
const checkEmail = debounce(async (email) => {
  const res = await fetch(`/api/check-email?email=${email}`);
  return res.ok ? null : 'Email already taken';
}, 500);
```

### Address Autocomplete Validation
```ts
// Verify selected address exists in Places API
const validateAddress = async (placeId) => {
  const details = await getPlaceDetails(placeId);
  return details ? null : 'Select a valid address';
};
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "forms",
  "displayName": "Forms",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771104377684,
    "commit": "https://github.com/openclaw/skills/commit/c9fbc59fedd066e96d4ab3371b0e07a684a6d942"
  },
  "history": []
}
```

