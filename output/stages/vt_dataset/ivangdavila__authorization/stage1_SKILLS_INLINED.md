---
name: Authorization
slug: authorization
version: 1.0.0
homepage: https://clawic.com/skills/authorization
description: Build secure access control with RBAC, ABAC, permissions, policies, and scope-based authorization.
metadata: {"clawdbot":{"emoji":"🔐","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User needs to control what actions users can perform. Agent handles permission design, role hierarchies, policy evaluation, and access control middleware.

## Quick Reference

| Topic | File |
|-------|------|
| RBAC vs ABAC comparison | `models.md` |
| Implementation patterns | `patterns.md` |
| Framework middleware | `middleware.md` |

## Core Rules

### 1. Auth ≠ Authorization
- **Authentication:** Who you are (login, OAuth, tokens)
- **Authorization:** What you can do (permissions, roles, policies)
- Never mix concerns — auth happens BEFORE authorization

### 2. Principle of Least Privilege
- Default deny — explicit grants only
- Users get minimum permissions for their job
- Audit permissions periodically (revoke unused)
- Temporary elevation over permanent grants

### 3. Choose the Right Model
| Model | Best For | Complexity |
|-------|----------|------------|
| ACL | Simple resource ownership | Low |
| RBAC | Organizational hierarchies | Medium |
| ABAC | Dynamic context-based rules | High |
| ReBAC | Social graphs, sharing | High |

Start simple → evolve when needed.

### 4. Role Design Patterns
- Roles represent jobs, not permissions
- Max 3 inheritance levels (admin → manager → user)
- Avoid role explosion — combine with ABAC for edge cases
- Document role definitions (what can this role DO?)

### 5. Permission Naming
```
resource:action:scope
documents:write:own     ← Can edit own documents
documents:write:team    ← Can edit team documents
documents:delete:all    ← Can delete any document
```

Consistent naming prevents ambiguity.

### 6. Policy Evaluation Order
1. Explicit deny → always wins
2. Explicit allow → checked second
3. No match → default deny
4. Log all denials for debugging

### 7. Never Hardcode
```javascript
// ❌ Bad — hardcoded role check
if (user.role === 'admin') { ... }

// ✅ Good — permission check
if (can(user, 'settings:update')) { ... }
```

Roles change. Permissions are stable.

## Common Traps

- Checking roles instead of permissions → brittle when roles change
- OR logic in permissions → "can edit OR is admin" creates backdoors
- Caching permissions too long → stale grants after role changes
- Frontend-only checks → always verify server-side
- God roles → split "admin" into specific permission sets
- Circular inheritance → A inherits B inherits A crashes system

## Security & Privacy

**Data that stays local:**
- All documentation and patterns are reference material
- No data collection or external requests

**This skill does NOT:**
- Access your codebase automatically
- Make network requests
- Store any user data

## Feedback

- If useful: `clawhub star authorization`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### middleware.md

# Framework Middleware — Authorization

## Express.js

```typescript
// middleware/authorize.ts
export function authorize(action: string) {
  return async (req, res, next) => {
    if (!req.user) {
      return res.status(401).json({ error: 'Unauthenticated' });
    }

    // Get resource from request if needed
    const resource = req.resource || null;

    if (!await can(req.user, action, resource)) {
      return res.status(403).json({ 
        error: 'Forbidden',
        required: action 
      });
    }

    next();
  };
}

// Usage
app.delete('/documents/:id', 
  requireAuth,
  loadDocument, // Sets req.resource
  authorize('documents:delete'),
  deleteDocumentHandler
);
```

---

## NestJS

```typescript
// decorators/permissions.decorator.ts
export const RequirePermissions = (...permissions: string[]) =>
  SetMetadata('permissions', permissions);

// guards/authorization.guard.ts
@Injectable()
export class AuthorizationGuard implements CanActivate {
  constructor(
    private reflector: Reflector,
    private authService: AuthService,
  ) {}

  async canActivate(context: ExecutionContext): Promise<boolean> {
    const permissions = this.reflector.get<string[]>(
      'permissions',
      context.getHandler(),
    );
    
    if (!permissions) return true;

    const request = context.switchToHttp().getRequest();
    const user = request.user;

    for (const permission of permissions) {
      if (!await this.authService.can(user, permission)) {
        throw new ForbiddenException(`Missing permission: ${permission}`);
      }
    }

    return true;
  }
}

// Usage
@Controller('documents')
export class DocumentsController {
  @Delete(':id')
  @RequirePermissions('documents:delete')
  async delete(@Param('id') id: string) {
    // ...
  }
}
```

---

## Next.js (App Router)

```typescript
// lib/authorize.ts
export async function authorize(
  user: User | null,
  action: string,
  resource?: any
) {
  if (!user) {
    redirect('/login');
  }

  if (!await can(user, action, resource)) {
    notFound(); // Or throw custom error
  }
}

// app/documents/[id]/edit/page.tsx
export default async function EditDocument({ params }) {
  const session = await getServerSession();
  const document = await getDocument(params.id);
  
  await authorize(session?.user, 'documents:write', document);
  
  return <DocumentEditor document={document} />;
}

// API Routes
// app/api/documents/[id]/route.ts
export async function DELETE(request, { params }) {
  const session = await getServerSession();
  const document = await getDocument(params.id);
  
  if (!await can(session?.user, 'documents:delete', document)) {
    return Response.json({ error: 'Forbidden' }, { status: 403 });
  }
  
  await deleteDocument(params.id);
  return Response.json({ success: true });
}
```

---

## Laravel

```php
// Policies/DocumentPolicy.php
class DocumentPolicy
{
    public function delete(User $user, Document $document): bool
    {
        // Owner can delete
        if ($document->user_id === $user->id) {
            return true;
        }
        
        // Admin can delete
        if ($user->hasPermission('documents:delete:all')) {
            return true;
        }
        
        return false;
    }
}

// Controller
class DocumentController extends Controller
{
    public function destroy(Document $document)
    {
        $this->authorize('delete', $document);
        
        $document->delete();
        return response()->noContent();
    }
}

// Or inline
public function destroy(Document $document)
{
    if ($user->cannot('delete', $document)) {
        abort(403);
    }
    // ...
}
```

---

## Django

```python
# permissions.py
from rest_framework.permissions import BasePermission

class CanDeleteDocument(BasePermission):
    def has_object_permission(self, request, view, obj):
        # Owner
        if obj.owner == request.user:
            return True
        
        # Admin
        if request.user.has_perm('documents.delete_any'):
            return True
            
        return False

# views.py
class DocumentViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated, CanDeleteDocument]
    
    def destroy(self, request, pk=None):
        document = self.get_object()  # Triggers permission check
        document.delete()
        return Response(status=204)
```

---

## Ruby on Rails (Pundit)

```ruby
# app/policies/document_policy.rb
class DocumentPolicy < ApplicationPolicy
  def destroy?
    # Owner
    record.user_id == user.id ||
    # Admin
    user.has_permission?('documents:delete:all')
  end
  
  class Scope < Scope
    def resolve
      if user.admin?
        scope.all
      else
        scope.where(user_id: user.id)
             .or(scope.where(team_id: user.team_ids))
      end
    end
  end
end

# app/controllers/documents_controller.rb
class DocumentsController < ApplicationController
  def destroy
    @document = Document.find(params[:id])
    authorize @document
    
    @document.destroy
    head :no_content
  end
  
  def index
    @documents = policy_scope(Document)
    render json: @documents
  end
end
```

---

## Common Middleware Pattern

All frameworks follow the same flow:

```
Request → Auth Middleware → Load Resource → Authorization Check → Handler
              ↓                   ↓                 ↓
         Set user on       Set resource on    Check can(user,
           request           request          action, resource)
```

**Key points:**
1. Auth first (who are you?)
2. Load resource (what are you accessing?)
3. Authorize (can you do this to it?)
4. Handle (execute the action)

### models.md

# Access Control Models — Authorization

## ACL (Access Control Lists)

**Concept:** Each resource has a list of who can do what.

```
document_123:
  - alice: read, write
  - bob: read
  - public: none
```

**Pros:** Simple, intuitive, direct control
**Cons:** Doesn't scale — 1000 users × 1000 resources = 1M entries

**Use when:** Small systems, file permissions, ownership-based access.

---

## RBAC (Role-Based Access Control)

**Concept:** Users have roles, roles have permissions.

```
Roles:
  editor: [documents:read, documents:write]
  viewer: [documents:read]

Users:
  alice: [editor]
  bob: [viewer]
```

**Hierarchy:** Roles can inherit from other roles.
```
admin → manager → employee → guest
         ↑ inherits all permissions below
```

**Pros:** Scales with organization, easy to audit, maps to jobs
**Cons:** Role explosion when edge cases appear

**Use when:** Organizations with clear job functions.

---

## ABAC (Attribute-Based Access Control)

**Concept:** Policies evaluate attributes of subject, resource, action, context.

```json
{
  "effect": "allow",
  "action": "documents:write",
  "condition": {
    "subject.department": "equals",
    "resource.department": true
  }
}
```

**Attributes:**
- **Subject:** user.role, user.department, user.clearance
- **Resource:** doc.owner, doc.classification, doc.department  
- **Action:** read, write, delete, share
- **Context:** time, location, device, risk_score

**Pros:** Extremely flexible, handles dynamic rules
**Cons:** Complex to debug, policy conflicts

**Use when:** Complex organizations, context-dependent access, compliance requirements.

---

## ReBAC (Relationship-Based Access Control)

**Concept:** Access based on relationships between entities.

```
alice --(owner)--> document_123
bob --(member)--> team_alpha
team_alpha --(viewer)--> document_123
∴ bob can view document_123
```

**Graph traversal:** Follow relationships to determine access.

**Pros:** Natural for social apps, sharing, organizational hierarchies
**Cons:** Complex queries, graph must stay consistent

**Use when:** Social features, shared workspaces, Google Docs-style permissions.

---

## Hybrid Approaches

Most real systems combine models:

```
RBAC for baseline     → "editors can edit"
+ ABAC for context    → "during business hours"
+ ReBAC for sharing   → "if shared with them"
```

**Evaluation order:**
1. RBAC grants base permissions
2. ABAC adds/restricts based on context
3. ReBAC handles explicit shares
4. Explicit deny always wins

---

## Decision Matrix

| Question | If Yes → |
|----------|----------|
| Do users own resources? | ACL or ReBAC |
| Clear organizational roles? | RBAC |
| Rules depend on context? | ABAC |
| Social sharing needed? | ReBAC |
| Compliance/audit required? | ABAC |
| Need to start simple? | RBAC → evolve |

### patterns.md

# Implementation Patterns — Authorization

## Permission Check Function

**Core pattern:** Single function for all permission checks.

```typescript
// Central authorization function
async function can(
  user: User,
  action: string,
  resource?: Resource
): Promise<boolean> {
  // 1. Get user permissions (from roles + direct grants)
  const permissions = await getPermissions(user);
  
  // 2. Check explicit deny first
  if (permissions.denied.includes(action)) return false;
  
  // 3. Check wildcard (admin)
  if (permissions.allowed.includes('*')) return true;
  
  // 4. Check specific permission
  if (permissions.allowed.includes(action)) return true;
  
  // 5. Check resource-specific (ownership, team)
  if (resource && await checkResourceAccess(user, action, resource)) {
    return true;
  }
  
  // 6. Default deny
  return false;
}
```

---

## Permission Caching

**Problem:** DB query per permission check = slow.

```typescript
// Cache permissions in JWT claims (short-lived)
const token = jwt.sign({
  sub: user.id,
  permissions: ['docs:read', 'docs:write'],
  roles: ['editor'],
  exp: Math.floor(Date.now() / 1000) + 3600 // 1 hour
}, secret);

// Or Redis cache (longer-lived, invalidatable)
await redis.setex(
  `permissions:${user.id}`,
  300, // 5 min TTL
  JSON.stringify(permissions)
);
```

**Invalidation triggers:**
- Role assignment changed
- User added/removed from team
- Resource sharing changed

---

## Scope Hierarchy

**Pattern:** Permissions have scope levels.

```
documents:read:own   → Only own documents
documents:read:team  → Own + team documents
documents:read:org   → Own + team + org documents
documents:read:all   → Everything (admin)
```

**Check with scope escalation:**
```typescript
function canWithScope(user, action, resource) {
  const scopes = ['own', 'team', 'org', 'all'];
  
  for (const scope of scopes) {
    if (user.permissions.includes(`${action}:${scope}`)) {
      if (matchesScope(user, resource, scope)) return true;
    }
  }
  return false;
}
```

---

## Policy as Code

**Pattern:** Define policies as data/code, not hardcoded conditionals.

```typescript
// policies.ts
export const policies = [
  {
    action: 'documents:delete',
    effect: 'allow',
    conditions: {
      'user.role': { in: ['admin', 'owner'] },
      'resource.status': { not: 'archived' }
    }
  },
  {
    action: 'documents:delete',
    effect: 'deny',
    conditions: {
      'context.isWeekend': true
    }
  }
];

// Evaluate against policies
function evaluate(user, action, resource, context) {
  const applicable = policies.filter(p => p.action === action);
  
  // Deny wins
  for (const policy of applicable) {
    if (policy.effect === 'deny' && matchConditions(policy, {user, resource, context})) {
      return false;
    }
  }
  
  // Then check allows
  for (const policy of applicable) {
    if (policy.effect === 'allow' && matchConditions(policy, {user, resource, context})) {
      return true;
    }
  }
  
  return false; // Default deny
}
```

---

## Resource-Level Checks

**Pattern:** Check at resource fetch, not just route.

```typescript
// ❌ Bad — only route protection
app.get('/documents/:id', requireAuth, async (req, res) => {
  const doc = await Document.findById(req.params.id);
  res.json(doc); // Anyone authenticated can see any doc!
});

// ✅ Good — resource-level check
app.get('/documents/:id', requireAuth, async (req, res) => {
  const doc = await Document.findById(req.params.id);
  
  if (!await can(req.user, 'documents:read', doc)) {
    return res.status(403).json({ error: 'Forbidden' });
  }
  
  res.json(doc);
});
```

---

## Batch Permission Checks

**Pattern:** Check multiple resources efficiently.

```typescript
// Get all documents user can access
async function getAccessibleDocuments(user, documents) {
  // Single query for user's permissions + team memberships
  const access = await getUserAccessContext(user);
  
  return documents.filter(doc => {
    // Check ownership
    if (doc.ownerId === user.id) return true;
    
    // Check team access
    if (access.teamIds.includes(doc.teamId)) return true;
    
    // Check explicit shares
    if (access.sharedResourceIds.includes(doc.id)) return true;
    
    return false;
  });
}
```

---

## Audit Logging

**Pattern:** Log every authorization decision.

```typescript
async function can(user, action, resource) {
  const decision = await evaluate(user, action, resource);
  
  await auditLog.create({
    timestamp: new Date(),
    userId: user.id,
    action,
    resourceId: resource?.id,
    resourceType: resource?.type,
    decision: decision ? 'allow' : 'deny',
    reason: decision.reason, // "role:admin" or "denied:no_permission"
    context: {
      ip: request.ip,
      userAgent: request.headers['user-agent']
    }
  });
  
  return decision.allowed;
}
```

Essential for compliance (SOC2, HIPAA, GDPR).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "authorization",
  "displayName": "Authorization",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771445809116,
    "commit": "https://github.com/openclaw/skills/commit/91df77f363d11db838de773f2cd65e412fda36b0"
  },
  "history": []
}
```

