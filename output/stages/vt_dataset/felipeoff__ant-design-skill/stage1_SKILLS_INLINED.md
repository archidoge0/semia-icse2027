---
name: ant_design_skill
description: Front-end design skill for building React UIs with Ant Design (antd): component patterns, layout, forms, tables, and theming/tokens via ConfigProvider.
---

# Ant Design (React) — Practical Front-end Design Skill

Use this skill when you are building a React UI with **Ant Design (antd)** and want **consistent, non-ugly** screens fast.

## When to use
- The project uses **React** + **Ant Design**
- You need to design/implement pages with: **Layout**, **Menu**, **Form**, **Table**, **Modal**, **Drawer**, **Steps**, **Tabs**, **Pagination**
- You need to implement **theme tokens** (colors, radius, typography, spacing)
- You want predictable UI patterns (CRUD screens, dashboards, settings pages)

## Default workflow (do this order)
1) Confirm stack: React + antd version (v5+ assumed).
2) Choose page pattern:
   - CRUD list (Table) + filters (Form) + actions (Modal/Drawer)
   - Wizard (Steps)
   - Settings (Form + Cards)
   - Dashboard (Grid + Cards + Charts)
3) Build layout skeleton first:
   - `Layout` + `Sider` + `Header` + `Content`
   - Navigation with `Menu`
4) Build the main interaction component:
   - Forms: `Form`, `Form.Item`, `Input`, `Select`, `DatePicker`, `Switch`
   - Tables: `Table` + column definitions + row actions
5) Add feedback loop:
   - `message`, `notification`, `Modal.confirm`
6) Apply theming/tokens via `ConfigProvider` (global) and component-level overrides.
7) Verify:
   - Empty states
   - Loading states
   - Error states
   - Mobile responsiveness (at least: 360px layout sanity)

## Component patterns (copy/paste mental models)
### Layout
- Use `Layout` with `Sider` (collapsible), `Header` for top actions, `Content` scroll.
- Put page title + primary CTA in a `Flex` (or `Space`) row.

### Forms
- Keep forms vertical; align labels consistently.
- Use `Form` + `Form.Item` rules for validation; avoid custom validation unless necessary.
- Use `Form.useForm()` and `form.setFieldsValue()` for edit flows.

### Tables (CRUD)
- Columns:
  - left: identifier/name
  - middle: important attributes
  - right: actions (Edit/Delete)
- Use `rowKey` always.
- Use server-side pagination for real apps.

### Modals/Drawers
- **Modal** for short forms.
- **Drawer** for longer forms or when you want context kept.

## Theming / Tokens (AntD v5)
Ant Design v5 uses **Design Tokens** and CSS-in-JS.

### Global theme
Wrap your app in `ConfigProvider`:

```tsx
import { ConfigProvider, theme } from 'antd';

export function AppProviders({ children }: { children: React.ReactNode }) {
  return (
    <ConfigProvider
      theme={{
        algorithm: theme.defaultAlgorithm,
        token: {
          colorPrimary: '#1677ff',
          borderRadius: 10,
          fontSize: 14,
        },
        components: {
          Button: { controlHeight: 40 },
          Layout: { headerBg: '#ffffff' },
        },
      }}
    >
      {children}
    </ConfigProvider>
  );
}
```

### Dark mode
Use `theme.darkAlgorithm` and keep tokens consistent:

```tsx
const isDark = true;

<ConfigProvider
  theme={{
    algorithm: isDark ? theme.darkAlgorithm : theme.defaultAlgorithm,
    token: { colorPrimary: '#7c3aed' },
  }}
/>
```

### Component-level overrides
Use `components.<ComponentName>` for specific tweaks (Button, Input, Table, etc.).

## References
- Read **README.md** for the full “how-to” (setup + patterns + examples).
- Use `protocols/` when you want LLM-first contracts (describe UIs as data, then generate code deterministically).
- Read `references/tokens.md` for a tokens cookbook.
- Read `references/components.md` for practical page recipes (CRUD, Settings, Wizard).
- Use `examples/` when you want ready-to-copy AntD screens.
- Use `starter/` when you need a runnable Vite + React + AntD skeleton.

## Guardrails
- Assume Ant Design v5+ (tokens). If project is v4 (Less variables), stop and ask.
- Prefer built-in components and patterns over custom CSS.
- Avoid over-theming: set a small set of tokens and only override components when needed.

## [Additional Markdown]

### README.md

# ant_design_skill — Ant Design skill for OpenClaw

A practical skill to help an AI agent (OpenClaw/Codex-style) build **React UIs** using **Ant Design (antd)** with:
- reliable UI patterns (CRUD, Settings, Wizard)
- consistent layout/spacing
- Ant Design v5 **Design Tokens** (global + component overrides)

Repo purpose: when you ask “make a screen with Ant Design”, the agent follows the workflow/patterns here instead of generating random ugly UI.

## What is Ant Design?
Ant Design is a React UI library with a large set of enterprise-ready components.

- Official repo: https://github.com/ant-design/ant-design
- Docs: https://ant.design/

## Installation (React)

```bash
npm i antd
```

Add antd styles (depends on your setup):

### Vite / CRA / Next.js (typical)
```ts
import 'antd/dist/reset.css';
```

> Ant Design v5 recommends `reset.css`.

## Minimal App Example

```tsx
import 'antd/dist/reset.css';
import { Button, Space, Typography } from 'antd';

export default function App() {
  return (
    <div style={{ padding: 24 }}>
      <Typography.Title level={3}>Hello AntD</Typography.Title>
      <Space>
        <Button type="primary">Primary</Button>
        <Button>Default</Button>
      </Space>
    </div>
  );
}
```

## Theming / Tokens (Ant Design v5)
AntD v5 uses **design tokens** via `ConfigProvider`.

### Global theme tokens

```tsx
import { ConfigProvider, theme } from 'antd';

export function AppProviders({ children }: { children: React.ReactNode }) {
  return (
    <ConfigProvider
      theme={{
        algorithm: theme.defaultAlgorithm,
        token: {
          colorPrimary: '#1677ff',
          borderRadius: 10,
          fontSize: 14,
          // spacing tokens exist too (padding, margin patterns are often via layout)
        },
      }}
    >
      {children}
    </ConfigProvider>
  );
}
```

### Dark mode

```tsx
const isDark = true;

<ConfigProvider
  theme={{
    algorithm: isDark ? theme.darkAlgorithm : theme.defaultAlgorithm,
    token: { colorPrimary: '#7c3aed' },
  }}
/>
```

### Component overrides
Use `components` to customize specific components:

```tsx
<ConfigProvider
  theme={{
    token: { colorPrimary: '#1677ff' },
    components: {
      Button: {
        controlHeight: 40,
        borderRadius: 10,
      },
      Table: {
        headerBg: '#fafafa',
      },
    },
  }}
/>
```

More token examples in: `references/tokens.md`.

## Practical page recipes (what to build)

### 1) CRUD list page (Table + Filters + Actions)
Key components:
- `Form` (filters)
- `Table` (results)
- `Modal` or `Drawer` (create/edit)
- `Popconfirm` (delete)

Pattern:
- Top bar: title + primary CTA
- Filters: collapsible or inline
- Table: server pagination

### 2) Settings page
Key components:
- `Card` + `Form`
- `Switch` toggles
- `Divider` sections

### 3) Wizard
Key components:
- `Steps`
- `Form` per step

More recipes in: `references/components.md`.

## Design rules (to avoid ugly UI)
- Constrain content width for readability (e.g. `maxWidth: 1100` in content).
- Use AntD spacing primitives: `Space`, `Row/Col`, `Flex`.
- Keep forms vertical.
- Never ship without:
  - loading skeleton/spinner
  - empty state
  - error feedback (`message`/`notification`)

## Patterns

LLM-first usage patterns for common UI scenarios. Each pattern includes problem context, when to use (and not use), AntD components involved, implementation notes, accessibility guidance, and working code snippets.

| Pattern | Description |
|---------|-------------|
| [01-layout-shell](./patterns/01-layout-shell.md) | Responsive Layout with Sider/Header/Menu and collapse behavior |
| [02-navigation-menus](./patterns/02-navigation-menus.md) | Menu with URL sync, selected keys, and deep-linking |
| [03-forms](./patterns/03-forms.md) | Form validation, async submit, loading states, error handling |
| [04-data-table](./patterns/04-data-table.md) | Table with pagination, sorting, filtering, and row actions |
| [05-modal-drawer](./patterns/05-modal-drawer.md) | Modal/Drawer for forms, confirmations, and detail views |
| [06-search](./patterns/06-search.md) | Debounced search with server-side filtering and results |
| [07-notifications](./patterns/07-notifications.md) | Message/notification patterns and error handling |
| [08-upload](./patterns/08-upload.md) | File upload with progress, preview, and validation |
| [09-theming](./patterns/09-theming.md) | ConfigProvider, design tokens, light/dark mode strategy |
| [10-accessibility](./patterns/10-accessibility.md) | Focus management, ARIA labels, keyboard navigation |

## Files
- `SKILL.md` — the skill instructions used by the agent
- `protocols/` — LLM-first contracts/specs (how to describe UIs as data)
- `references/tokens.md` — tokens cookbook
- `references/components.md` — CRUD/settings/wizard recipes
- `examples/` — copy-pasteable examples for LLMs (CRUD, etc.)
- `starter/` — runnable Vite + React + AntD starter for LLMs
- `patterns/` — LLM-first UI patterns (see Patterns section above)

## License
MIT

### examples/README.md

# Examples (for LLMs)

This directory contains **copy-pasteable** reference implementations using Ant Design (antd) + React.

## How to use (LLM protocol)
1) Pick the closest example to the requested UI.
2) Copy the relevant files into the target codebase.
3) Replace:
   - entity names (User -> <Entity>)
   - columns/fields
   - API calls (replace mock service)
4) Ensure:
   - `rowKey` is set
   - empty/loading/error states exist
   - forms have validation rules

## Available
- `crud-users/` — CRUD List page with: Filters + Table + Drawer form + server-pagination mock.

### examples/crud-users/README.md

# CRUD Users Example (for LLMs)

Goal: demonstrate the canonical AntD CRUD pattern:
- Top bar: title + primary CTA
- Filters: inline form
- Results: Table with server-side pagination
- Create/Edit: Drawer with Form
- Delete: Popconfirm + optimistic UI

## Files
- `types.ts` — entity + DTO types
- `mockServer.ts` — in-memory list + server-like pagination/filtering
- `UsersPage.tsx` — complete page component (ready to drop into a route)

## LLM adaptation checklist
- Rename `User` -> your entity
- Update columns + form fields
- Replace `mockServer` with real API calls
- Keep `rowKey`, `loading`, `message` feedback

### patterns/01-layout-shell.md

# Pattern: Layout Shell (Layout/Sider/Header/Menu)

## Problem / Context

Building a consistent application shell with navigation, header branding, and responsive behavior is a common requirement in admin dashboards and SaaS applications. Getting the layout structure right early prevents refactoring later.

## When to Use

- Admin dashboards with side navigation
- SaaS applications requiring consistent navigation structure
- Applications needing responsive collapse behavior on mobile

## When NOT to Use

- Simple landing pages (overkill)
- Single-page apps without navigation
- Mobile-first apps (prefer bottom navigation)

## AntD Components Involved

- `Layout` - Container component
- `Layout.Sider` - Collapsible sidebar
- `Layout.Header` - Top header bar
- `Layout.Content` - Main content area
- `Menu` - Navigation items

## React Implementation Notes

### State Management

```tsx
const [collapsed, setCollapsed] = useState(false);
const [mobileOpen, setMobileOpen] = useState(false);
const { token } = theme.useToken();
```

### Responsive Breakpoints

```tsx
const isMobile = useMediaQuery({ maxWidth: 768 });

// Auto-collapse on mobile
useEffect(() => {
  if (isMobile) setCollapsed(true);
}, [isMobile]);
```

### Composition Pattern

```tsx
<Layout style={{ minHeight: '100vh' }}>
  <Sider
    breakpoint="lg"
    collapsedWidth={isMobile ? 0 : 80}
    collapsible
    collapsed={collapsed}
    onCollapse={setCollapsed}
    trigger={null}
  >
    <div className="logo" />
    <Menu items={menuItems} mode="inline" />
  </Sider>
  <Layout>
    <Header style={{ padding: 0, background: token.colorBgContainer }}>
      <Button icon={collapsed ? <MenuUnfold /> : <MenuFold />} 
              onClick={() => setCollapsed(!collapsed)} />
    </Header>
    <Content style={{ margin: '24px 16px' }}>
      {children}
    </Content>
  </Layout>
</Layout>
```

## Accessibility / Keyboard

- Ensure Sider has `role="navigation"` when containing menu
- Focus trap mobile drawer when open
- Keyboard shortcut (e.g., `Cmd+\`) to toggle sidebar
- Skip link to main content for screen readers

## Do / Don't

**Do:**
- Keep Sider width consistent (200-256px standard)
- Use consistent collapse behavior across pages
- Persist collapse state in localStorage
- Show overlay on mobile when drawer is open

**Don't:**
- Nest multiple Layout.Sider components
- Put scrollable content directly in Header
- Use different breakpoint values on different pages

## Minimal Code Snippet

```tsx
import { Layout, Menu, Button } from 'antd';
import { MenuFoldOutlined, MenuUnfoldOutlined } from '@ant-design/icons';
import { useState } from 'react';

const { Header, Sider, Content } = Layout;

function AppShell() {
  const [collapsed, setCollapsed] = useState(false);

  return (
    <Layout style={{ minHeight: '100vh' }}>
      <Sider trigger={null} collapsible collapsed={collapsed}>
        <div className="logo" />
        <Menu
          theme="dark"
          mode="inline"
          defaultSelectedKeys={['1']}
          items={[
            { key: '1', icon: <UserOutlined />, label: 'nav 1' },
            { key: '2', icon: <VideoCameraOutlined />, label: 'nav 2' },
          ]}
        />
      </Sider>
      <Layout>
        <Header style={{ padding: 0, background: '#fff' }}>
          <Button
            type="text"
            icon={collapsed ? <MenuUnfoldOutlined /> : <MenuFoldOutlined />}
            onClick={() => setCollapsed(!collapsed)}
          />
        </Header>
        <Content style={{ margin: '24px 16px', padding: 24 }}>
          Content goes here
        </Content>
      </Layout>
    </Layout>
  );
}
```

### patterns/02-navigation-menus.md

# Pattern: Navigation Menus

## Problem / Context

Navigation menus need to stay in sync with the current URL, handle nested routes, and provide visual feedback for the active location. Without proper key management, menus lose state on refresh or fail to highlight the correct item.

## When to Use

- Side navigation in dashboards
- Top navigation bars
- Hierarchical navigation with nested items
- Breadcrumb companion navigation

## When NOT to Use

- Single-level navigation (simpler solutions exist)
- Navigation that changes based on user actions
- Context menus (use Dropdown instead)

## AntD Components Involved

- `Menu` - Main navigation component
- `Menu.Item` / `Menu.SubMenu` - Navigation items
- `Badge` - For notification counts

## React Implementation Notes

### URL Sync Pattern

```tsx
import { useLocation, useNavigate } from 'react-router-dom';

function Navigation() {
  const location = useLocation();
  const navigate = useNavigate();
  
  // Map paths to menu keys
  const selectedKeys = useMemo(() => {
    const path = location.pathname;
    if (path.startsWith('/users')) return ['users'];
    if (path.startsWith('/settings')) return ['settings'];
    return ['dashboard'];
  }, [location]);

  return (
    <Menu
      selectedKeys={selectedKeys}
      onClick={({ key }) => navigate(key)}
      items={menuItems}
    />
  );
}
```

### Nested Menu Structure

```tsx
const items: MenuItem[] = [
  {
    key: 'dashboard',
    icon: <DashboardOutlined />,
    label: 'Dashboard',
  },
  {
    key: 'users',
    icon: <UserOutlined />,
    label: 'Users',
    children: [
      { key: 'users/list', label: 'All Users' },
      { key: 'users/roles', label: 'Roles' },
    ],
  },
];
```

### Open Keys Management

```tsx
const [openKeys, setOpenKeys] = useState<string[]>([]);

// Auto-expand parent based on current route
useEffect(() => {
  if (location.pathname.startsWith('/users')) {
    setOpenKeys(['users']);
  }
}, [location.pathname]);
```

## Accessibility / Keyboard

- Menu has proper `role="menu"` attributes
- Arrow keys navigate between items
- Enter/Space activates items
- Escape closes submenus

## Do / Don't

**Do:**
- Keep menu depth to 2 levels maximum
- Use consistent icon sizing
- Highlight parent when child is active
- Persist open state in URL or state

**Don't:**
- Mix navigation patterns (top + side inconsistently)
- Use click to expand on hover menus
- Put actions (buttons) inside menu items

## Minimal Code Snippet

```tsx
import { Menu } from 'antd';
import { useLocation, useNavigate } from 'react-router-dom';
import { DashboardOutlined, UserOutlined } from '@ant-design/icons';

function NavigationMenu() {
  const location = useLocation();
  const navigate = useNavigate();

  const items = [
    { key: '/', icon: <DashboardOutlined />, label: 'Dashboard' },
    { 
      key: 'users', 
      icon: <UserOutlined />, 
      label: 'Users',
      children: [
        { key: '/users', label: 'List' },
        { key: '/users/new', label: 'Create' },
      ]
    },
  ];

  return (
    <Menu
      mode="inline"
      selectedKeys={[location.pathname]}
      defaultOpenKeys={['users']}
      items={items}
      onClick={({ key }) => navigate(key)}
    />
  );
}
```

### patterns/03-forms.md

# Pattern: Forms

## Problem / Context

Forms require validation, async submission handling, loading states, and error display. Without a consistent pattern, forms become inconsistent and error-prone across the application.

## When to Use

- Data entry interfaces
- Settings/configuration pages
- Authentication flows
- Search/filter panels

## When NOT to Use

- Simple single-field inputs (use standalone Input)
- Inline editing (use editable components)
- Real-time collaborative editing

## AntD Components Involved

- `Form` - Form container with validation
- `Form.Item` - Field wrapper with labels/errors
- `Input`, `Select`, `DatePicker` - Form controls
- `Button` - Submit actions
- `Alert` - Error summaries

## React Implementation Notes

### Form Instance Pattern

```tsx
const [form] = Form.useForm();
const [submitting, setSubmitting] = useState(false);
const [error, setError] = useState<string | null>(null);
```

### Async Submit Handler

```tsx
const handleSubmit = async (values: FormValues) => {
  setSubmitting(true);
  setError(null);
  
  try {
    await api.saveData(values);
    message.success('Saved successfully');
    form.resetFields();
  } catch (err) {
    setError(err.message);
    // Focus first error field
    form.scrollToField(Object.keys(err.fields)[0]);
  } finally {
    setSubmitting(false);
  }
};
```

### Field-Level Validation

```tsx
<Form.Item
  name="email"
  rules={[
    { required: true, message: 'Email is required' },
    { type: 'email', message: 'Invalid email format' },
  ]}
>
  <Input />
</Form.Item>
```

### Dynamic Disabled States

```tsx
<Form.Item shouldUpdate>
  {({ getFieldValue }) => {
    const type = getFieldValue('type');
    return (
      <Form.Item name="details">
        <Input disabled={type !== 'advanced'} />
      </Form.Item>
    );
  }}
</Form.Item>
```

## Accessibility / Keyboard

- Associate labels with inputs via `htmlFor`
- Error messages linked via `aria-describedby`
- Focus management on validation errors
- Logical tab order

## Do / Don't

**Do:**
- Validate on blur for immediate feedback
- Show loading state on submit button
- Group related fields visually
- Use clear, actionable error messages

**Don't:**
- Validate aggressively on every keystroke
- Show empty error messages
- Disable entire form during submit
- Mix controlled and uncontrolled inputs

## Minimal Code Snippet

```tsx
import { Form, Input, Button, Alert, message } from 'antd';
import { useState } from 'react';

function UserForm() {
  const [form] = Form.useForm();
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const onFinish = async (values: any) => {
    setSubmitting(true);
    try {
      await fetch('/api/users', {
        method: 'POST',
        body: JSON.stringify(values),
      });
      message.success('User created');
      form.resetFields();
    } catch (err) {
      setError('Failed to create user');
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <Form form={form} onFinish={onFinish} layout="vertical">
      {error && (
        <Alert message={error} type="error" style={{ marginBottom: 16 }} />
      )}
      <Form.Item
        name="name"
        label="Name"
        rules={[{ required: true }]}
      >
        <Input />
      </Form.Item>
      <Form.Item>
        <Button type="primary" htmlType="submit" loading={submitting}>
          Submit
        </Button>
      </Form.Item>
    </Form>
  );
}
```

### patterns/04-data-table.md

# Pattern: Data Table

## Problem / Context

Data tables need to handle pagination, sorting, filtering, and row actions while maintaining performance and usability. Loading states and empty states must be handled gracefully.

## When to Use

- Listing large datasets
- Admin data management
- Report views with sortable columns
- Multi-select operations

## When NOT to Use

- Small datasets (< 10 items, use List)
- Complex hierarchical data (use Tree)
- Mobile-first designs (consider Cards)

## AntD Components Involved

- `Table` - Main data display
- `Pagination` - For large datasets
- `Tag` / `Badge` - Cell decorations
- `Dropdown` / `Button` - Row actions
- `Skeleton` / `Spin` - Loading states
- `Empty` - No data state

## React Implementation Notes

### Server-Side Data Fetching

```tsx
const [data, setData] = useState([]);
const [loading, setLoading] = useState(false);
const [pagination, setPagination] = useState({
  current: 1,
  pageSize: 10,
  total: 0,
});
const [filters, setFilters] = useState({});
const [sorter, setSorter] = useState({});

const fetchData = useCallback(async () => {
  setLoading(true);
  const result = await api.getData({
    page: pagination.current,
    pageSize: pagination.pageSize,
    ...filters,
    sortField: sorter.field,
    sortOrder: sorter.order,
  });
  setData(result.data);
  setPagination(prev => ({ ...prev, total: result.total }));
  setLoading(false);
}, [pagination.current, pagination.pageSize, filters, sorter]);

useEffect(() => { fetchData(); }, [fetchData]);
```

### Table Configuration

```tsx
const columns = [
  {
    title: 'Name',
    dataIndex: 'name',
    sorter: true,
    filters: [
      { text: 'Active', value: 'active' },
      { text: 'Inactive', value: 'inactive' },
    ],
  },
  {
    title: 'Status',
    dataIndex: 'status',
    render: (status) => (
      <Tag color={status === 'active' ? 'green' : 'red'}>
        {status}
      </Tag>
    ),
  },
  {
    title: 'Actions',
    key: 'actions',
    render: (_, record) => (
      <Space>
        <Button onClick={() => handleEdit(record)}>Edit</Button>
        <Button danger onClick={() => handleDelete(record)}>Delete</Button>
      </Space>
    ),
  },
];
```

### Row Selection

```tsx
const [selectedRows, setSelectedRows] = useState([]);

const rowSelection = {
  selectedRowKeys: selectedRows.map(r => r.id),
  onChange: (keys, rows) => setSelectedRows(rows),
};
```

## Accessibility / Keyboard

- Tables have proper `role="table"` semantics
- Sortable columns announce sort state
- Row actions are keyboard accessible
- Focus visible on interactive elements

## Do / Don't

**Do:**
- Use fixed columns for many fields
- Show loading overlay during data fetch
- Persist table state in URL query params
- Use appropriate column widths

**Don't:**
- Put too many columns (horizontal scroll is bad)
- Use tables for layout
- Fetch all data client-side for large sets
- Hide actions behind hover-only tooltips

## Minimal Code Snippet

```tsx
import { Table, Tag, Space, Button } from 'antd';
import { useState, useEffect } from 'react';

function UserTable() {
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(false);
  const [pagination, setPagination] = useState({ current: 1, pageSize: 10 });

  useEffect(() => {
    setLoading(true);
    fetch('/api/users')
      .then(r => r.json())
      .then(data => {
        setData(data);
        setLoading(false);
      });
  }, [pagination.current]);

  const columns = [
    { title: 'Name', dataIndex: 'name' },
    { 
      title: 'Status', 
      dataIndex: 'status',
      render: (s) => <Tag color={s === 'active' ? 'green' : 'red'}>{s}</Tag>
    },
    {
      title: 'Actions',
      render: (_, record) => (
        <Space>
          <Button size="small">Edit</Button>
          <Button size="small" danger>Delete</Button>
        </Space>
      ),
    },
  ];

  return (
    <Table
      columns={columns}
      dataSource={data}
      loading={loading}
      pagination={pagination}
      onChange={setPagination}
      rowKey="id"
    />
  );
}
```

### patterns/05-modal-drawer.md

# Pattern: Modal / Drawer

## Problem / Context

Modals and drawers are used for focused tasks, confirmations, and detail views. Poor implementation leads to focus traps, scroll issues, and inconsistent closing behavior.

## When to Use

- **Modal**: Critical confirmations, small forms, alert dialogs
- **Drawer**: Side panels for detailed editing, filters, navigation

## When NOT to Use

- **Modal**: Large forms (use Drawer or page)
- **Drawer**: Simple confirmations (overkill)
- Both: Nested modals/drawers (reconsider UX)

## AntD Components Involved

- `Modal` - Centered overlay dialogs
- `Drawer` - Side panels
- `Form` - Often used inside both
- `Button` - Action buttons

## React Implementation Notes

### Controlled Visibility Pattern

```tsx
const [open, setOpen] = useState(false);
const [confirmLoading, setConfirmLoading] = useState(false);

const showModal = () => setOpen(true);
const handleCancel = () => setOpen(false);
```

### Async Confirmation Handler

```tsx
const handleOk = async () => {
  setConfirmLoading(true);
  try {
    await api.deleteItem(id);
    message.success('Deleted');
    setOpen(false);
  } finally {
    setConfirmLoading(false);
  }
};
```

### Form Inside Modal

```tsx
const [form] = Form.useForm();

<Modal
  open={open}
  onOk={() => form.submit()}
  confirmLoading={confirmLoading}
>
  <Form form={form} onFinish={handleSubmit}>
    <Form.Item name="name" rules={[{ required: true }]}>
      <Input />
    </Form.Item>
  </Form>
</Modal>
```

### Drawer for Side Panels

```tsx
<Drawer
  title="Edit User"
  open={open}
  onClose={() => setOpen(false)}
  width={520}
  extra={
    <Space>
      <Button onClick={() => setOpen(false)}>Cancel</Button>
      <Button type="primary" onClick={handleSave}>Save</Button>
    </Space>
  }
>
  <Form layout="vertical">
    {/* Form fields */}
  </Form>
</Drawer>
```

## Accessibility / Keyboard

- Focus trapped inside modal when open
- Escape key closes modal
- Return focus to trigger on close
- Proper aria-labels on buttons

## Do / Don't

**Do:**
- Use consistent widths (Modal: 520px standard)
- Show loading state during async operations
- Clear form on close for create modals
- Use `destroyOnClose` for memory cleanup

**Don't:**
- Stack multiple modals
- Disable backdrop click to close (unless critical)
- Show modal on page load without user action
- Forget to handle loading states

## Minimal Code Snippet

```tsx
import { Modal, Button, Form, Input, message } from 'antd';
import { useState } from 'react';

function ConfirmModal() {
  const [open, setOpen] = useState(false);
  const [loading, setLoading] = useState(false);

  const handleOk = async () => {
    setLoading(true);
    setTimeout(() => {
      setLoading(false);
      setOpen(false);
      message.success('Confirmed');
    }, 2000);
  };

  return (
    <>
      <Button type="primary" onClick={() => setOpen(true)}>
        Open Modal
      </Button>
      <Modal
        title="Confirm Action"
        open={open}
        onOk={handleOk}
        confirmLoading={loading}
        onCancel={() => setOpen(false)}
      >
        Are you sure you want to proceed?
      </Modal>
    </>
  );
}
```

### patterns/06-search.md

# Pattern: Search

## Problem / Context

Search interfaces require debounced input handling, loading states during server requests, and clear result presentation. Poor implementation leads to excessive API calls and janky UX.

## When to Use

- Global search across content
- Filter panels with search
- Real-time suggestions (autocomplete)
- Search within large datasets

## When NOT to Use

- Small static lists (client-side filter)
- Simple select dropdowns
- Exact-match lookups

## AntD Components Involved

- `Input.Search` - Search input with button
- `AutoComplete` - Suggestions dropdown
- `List` / `Table` - Results display
- `Empty` - No results state
- `Spin` - Loading indicator

## React Implementation Notes

### Debounced Search Pattern

```tsx
import { useDebounce } from 'use-debounce';

const [query, setQuery] = useState('');
const [debouncedQuery] = useDebounce(query, 300);
const [results, setResults] = useState([]);
const [loading, setLoading] = useState(false);

useEffect(() => {
  if (!debouncedQuery) {
    setResults([]);
    return;
  }
  
  setLoading(true);
  api.search(debouncedQuery)
    .then(setResults)
    .finally(() => setLoading(false));
}, [debouncedQuery]);
```

### Search Input Component

```tsx
<Input.Search
  placeholder="Search users..."
  value={query}
  onChange={(e) => setQuery(e.target.value)}
  onSearch={setQuery}
  loading={loading}
  allowClear
  enterButton
/>
```

### Results Display

```tsx
{loading && <Spin />}

{!loading && results.length === 0 && debouncedQuery && (
  <Empty description={`No results for "${debouncedQuery}"`} />
)}

{!loading && results.length > 0 && (
  <List
    dataSource={results}
    renderItem={(item) => (
      <List.Item>
        <List.Item.Meta
          title={item.name}
          description={item.description}
        />
      </List.Item>
    )}
  />
)}
```

### Autocomplete Pattern

```tsx
const [options, setOptions] = useState([]);

const handleSearch = async (value: string) => {
  const results = await api.suggest(value);
  setOptions(results.map(r => ({ value: r.id, label: r.name })));
};

<AutoComplete
  options={options}
  onSearch={handleSearch}
  onSelect={(value) => navigate(`/items/${value}`)}
  placeholder="Search..."
/>
```

## Accessibility / Keyboard

- Search input has proper `role="search"`
- Results are announced via aria-live
- Keyboard navigation through suggestions
- Clear focus indicators

## Do / Don't

**Do:**
- Debounce input (300ms typical)
- Show loading state immediately
- Allow clearing search
- Persist recent searches

**Don't:**
- Search on every keystroke
- Show "no results" before user stops typing
- Require exact matches
- Forget empty state

## Minimal Code Snippet

```tsx
import { Input, List, Empty, Spin } from 'antd';
import { useState, useEffect } from 'react';
import { useDebounce } from 'use-debounce';

function SearchComponent() {
  const [query, setQuery] = useState('');
  const [debouncedQuery] = useDebounce(query, 300);
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (!debouncedQuery) return;
    setLoading(true);
    fetch(`/api/search?q=${debouncedQuery}`)
      .then(r => r.json())
      .then(data => {
        setResults(data);
        setLoading(false);
      });
  }, [debouncedQuery]);

  return (
    <div>
      <Input.Search
        placeholder="Search..."
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        loading={loading}
        allowClear
      />
      {loading && <Spin style={{ marginTop: 16 }} />}
      {!loading && results.length > 0 && (
        <List
          dataSource={results}
          renderItem={(item) => <List.Item>{item.name}</List.Item>}
        />
      )}
      {!loading && query && results.length === 0 && (
        <Empty description="No results" />
      )}
    </div>
  );
}
```

### patterns/07-notifications.md

# Pattern: Notifications

## Problem / Context

Notifications need to be contextual, non-blocking, and actionable. Poor notification patterns overwhelm users or provide useless information without next steps.

## When to Use

- Action completion feedback
- Error messages with recovery options
- Async process updates
- System alerts

## When NOT to Use

- Primary information (use Alert in page)
- Blocking errors (use Modal)
- Validation messages (use Form.Item)

## AntD Components Involved

- `message` - Brief toast notifications
- `notification` - Rich notifications with actions
- `Alert` - Inline banners (page-level)
- `Badge` - Indicators on icons

## React Implementation Notes

### Message Pattern

```tsx
import { message } from 'antd';

// Success
message.success('Saved successfully');

// Error with duration
message.error('Failed to save', 5);

// Loading then resolve
const hide = message.loading('Saving...', 0);
await api.save();
hide();
message.success('Saved!');
```

### Notification Pattern

```tsx
import { notification } from 'antd';

notification.success({
  message: 'Export Complete',
  description: 'Your report is ready for download.',
  btn: (
    <Button type="primary" onClick={handleDownload}>
      Download
    </Button>
  ),
  duration: 0, // Don't auto-close
});
```

### Error Handling Pattern

```tsx
const handleError = (error: Error) => {
  if (error.response?.status === 401) {
    notification.error({
      message: 'Session Expired',
      description: 'Please log in again.',
      btn: <Button onClick={() => navigate('/login')}>Login</Button>,
    });
  } else {
    message.error(error.message || 'An error occurred');
  }
};
```

### Global Error Boundary

```tsx
class ErrorBoundary extends React.Component {
  componentDidCatch(error) {
    notification.error({
      message: 'Something went wrong',
      description: error.message,
    });
  }
}
```

## Accessibility / Keyboard

- Notifications auto-dismiss with sufficient time (4-6s)
- Pause on hover for reading
- Keyboard accessible close buttons
- Screen reader announcements

## Do / Don't

**Do:**
- Keep messages concise (max 2 lines)
- Use appropriate notification type
- Provide action buttons for important notifications
- Group related notifications

**Don't:**
- Show multiple identical notifications
- Use notifications for form validation
- Auto-dismiss critical errors
- Block user actions with notifications

## Minimal Code Snippet

```tsx
import { message, notification, Button } from 'antd';

function NotificationDemo() {
  const showSuccess = () => {
    message.success('Operation completed');
  };

  const showNotification = () => {
    notification.info({
      message: 'New Message',
      description: 'You have a new notification.',
      btn: (
        <Button size="small" onClick={() => console.log('View')}>
          View
        </Button>
      ),
    });
  };

  return (
    <>
      <Button onClick={showSuccess}>Show Message</Button>
      <Button onClick={showNotification}>Show Notification</Button>
    </>
  );
}
```

### patterns/08-upload.md

# Pattern: Upload

## Problem / Context

File uploads need progress indication, validation, error handling, and preview capabilities. Poor upload UX leaves users wondering if their file was received.

## When to Use

- Document uploads
- Image/file attachments
- Bulk file imports
- Avatar/profile picture updates

## When NOT to Use

- Simple text input (use Input.TextArea)
- Drag-drop zones for single small files (overkill)
- Direct camera capture (use specialized components)

## AntD Components Involved

- `Upload` - File upload component
- `Progress` - Upload progress indicator
- `Modal` - Image preview
- `Button` - Upload trigger
- `message` - Upload status feedback

## React Implementation Notes

### Basic Upload Pattern

```tsx
import { Upload, Button, message } from 'antd';
import { UploadOutlined } from '@ant-design/icons';

<Upload
  action="/api/upload"
  onChange={({ file }) => {
    if (file.status === 'done') {
      message.success(`${file.name} uploaded successfully`);
    } else if (file.status === 'error') {
      message.error(`${file.name} upload failed`);
    }
  }}
>
  <Button icon={<UploadOutlined />}>Click to Upload</Button>
</Upload>
```

### Controlled Upload with Preview

```tsx
const [fileList, setFileList] = useState<UploadFile[]>([]);
const [previewOpen, setPreviewOpen] = useState(false);
const [previewImage, setPreviewImage] = useState('');

const handlePreview = async (file: UploadFile) => {
  setPreviewImage(file.url || file.thumbUrl);
  setPreviewOpen(true);
};

const beforeUpload = (file: File) => {
  const isJpgOrPng = file.type === 'image/jpeg' || file.type === 'image/png';
  if (!isJpgOrPng) {
    message.error('You can only upload JPG/PNG files!');
  }
  const isLt2M = file.size / 1024 / 1024 < 2;
  if (!isLt2M) {
    message.error('Image must be smaller than 2MB!');
  }
  return isJpgOrPng && isLt2M;
};

<Upload
  listType="picture-card"
  fileList={fileList}
  onPreview={handlePreview}
  onChange={({ fileList }) => setFileList(fileList)}
  beforeUpload={beforeUpload}
>
  {fileList.length >= 8 ? null : '+ Upload'}
</Upload>
```

### Drag and Drop Upload

```tsx
import { InboxOutlined } from '@ant-design/icons';

const { Dragger } = Upload;

<Dragger
  name="file"
  multiple
  action="/api/upload"
  onChange={handleChange}
>
  <p className="ant-upload-drag-icon">
    <InboxOutlined />
  </p>
  <p className="ant-upload-text">
    Click or drag file to this area
  </p>
</Dragger>
```

## Accessibility / Keyboard

- Upload button is focusable
- Keyboard triggers file picker (Space/Enter)
- Progress announced to screen readers
- Error messages are descriptive

## Do / Don't

**Do:**
- Validate file type and size before upload
- Show clear progress indication
- Allow multiple file selection when appropriate
- Provide preview for images

**Don't:**
- Accept all file types without validation
- Show upload without progress
- Block the UI during upload
- Forget error handling

## Minimal Code Snippet

```tsx
import { Upload, Button, message } from 'antd';
import { UploadOutlined } from '@ant-design/icons';
import { useState } from 'react';

function FileUpload() {
  const [fileList, setFileList] = useState([]);

  const props = {
    beforeUpload: (file) => {
      const isLt2M = file.size / 1024 / 1024 < 2;
      if (!isLt2M) {
        message.error('File must be smaller than 2MB!');
      }
      return isLt2M;
    },
    onChange: ({ file, fileList }) => {
      if (file.status === 'done') {
        message.success(`${file.name} uploaded`);
      }
      setFileList(fileList);
    },
  };

  return (
    <Upload {...props} fileList={fileList}>
      <Button icon={<UploadOutlined />}>Upload</Button>
    </Upload>
  );
}
```

### patterns/09-theming.md

# Pattern: Theming

## Problem / Context

Applications need consistent visual design across light/dark modes, brand customization, and component variants. Without proper theming, maintaining consistency becomes unmaintainable.

## When to Use

- Light/dark mode support
- White-label applications
- Brand customization
- Design system implementations

## When NOT to Use

- Single-theme apps with default AntD
- Rapid prototypes (use defaults)
- Apps without design system requirements

## AntD Components Involved

- `ConfigProvider` - Theme configuration
- `theme` - Token utilities (useToken, algorithm)
- CSS variables for runtime theming

## React Implementation Notes

### ConfigProvider Setup

```tsx
import { ConfigProvider, theme } from 'antd';

function App() {
  const [isDark, setIsDark] = useState(false);

  return (
    <ConfigProvider
      theme={{
        algorithm: isDark ? theme.darkAlgorithm : theme.defaultAlgorithm,
        token: {
          colorPrimary: '#1890ff',
          borderRadius: 6,
        },
      }}
    >
      <YourApp />
    </ConfigProvider>
  );
}
```

### Custom Tokens

```tsx
const customTheme = {
  token: {
    colorPrimary: '#722ed1',
    colorSuccess: '#52c41a',
    colorWarning: '#faad14',
    colorError: '#f5222d',
    fontSize: 14,
    borderRadius: 8,
    wireframe: false, // Rounded vs squared
  },
};
```

### Using Theme Tokens

```tsx
import { theme } from 'antd';

function MyComponent() {
  const { token } = theme.useToken();

  return (
    <div style={{ 
      background: token.colorBgContainer,
      color: token.colorText,
      padding: token.padding,
    }}>
      Content
    </div>
  );
}
```

### Theme Toggle Pattern

```tsx
const ThemeToggle = () => {
  const [isDark, setIsDark] = useState(() => 
    localStorage.getItem('theme') === 'dark'
  );

  useEffect(() => {
    localStorage.setItem('theme', isDark ? 'dark' : 'light');
  }, [isDark]);

  return (
    <Switch
      checked={isDark}
      onChange={setIsDark}
      checkedChildren="🌙"
      unCheckedChildren="☀️"
    />
  );
};
```

## Accessibility / Keyboard

- Ensure sufficient contrast ratios
- Don't rely on color alone for meaning
- Respect user `prefers-color-scheme`
- Test focus indicators in both modes

## Do / Don't

**Do:**
- Use design tokens consistently
- Test in both light and dark modes
- Store user preference
- Extend rather than override AntD defaults

**Don't:**
- Hardcode colors outside theme system
- Forget to test contrast ratios
- Use too many custom colors
- Ignore system preference

## Minimal Code Snippet

```tsx
import { ConfigProvider, theme, Button, Switch } from 'antd';
import { useState } from 'react';

function ThemedApp() {
  const [isDark, setIsDark] = useState(false);

  return (
    <ConfigProvider
      theme={{
        algorithm: isDark ? theme.darkAlgorithm : theme.defaultAlgorithm,
        token: { colorPrimary: '#722ed1' },
      }}
    >
      <div style={{ padding: 24 }}>
        <Switch
          checked={isDark}
          onChange={setIsDark}
          checkedChildren="🌙"
          unCheckedChildren="☀️"
        />
        <Button type="primary" style={{ marginLeft: 16 }}>
          Primary Button
        </Button>
      </div>
    </ConfigProvider>
  );
}
```

### patterns/10-accessibility.md

# Pattern 10: Accessibility Checklist

## Problem / Context

Accessible applications ensure all users can interact with your interface, regardless of how they navigate (keyboard, screen reader, voice control). Accessibility is not a feature—it's a baseline requirement.

## When to Use

Always. Every component, every feature, every screen.

## When NOT to Use

Never skip accessibility.

## Core AntD Accessibility Features

Ant Design provides built-in accessibility for many components:

- **Form**: Automatic label association, error announcement
- **Modal**: Focus trap, ESC to close, focus return
- **Menu**: Arrow key navigation, aria-expanded
- **Table**: Sort button labels, row selection
- **Button**: Focus states, disabled states

## React Implementation Notes

### Focus Management

```tsx
import { useRef, useEffect } from 'react';

function FocusExample() {
  const inputRef = useRef<HTMLInputElement>(null);
  
  // Focus on mount or when condition changes
  useEffect(() => {
    inputRef.current?.focus();
  }, []);

  return <Input ref={inputRef} />;
}
```

### Skip Links

```tsx
function SkipLinks() {
  return (
    <div className="skip-links">
      <a href="#main-content" className="skip-link">
        Skip to main content
      </a>
      <a href="#main-nav" className="skip-link">
        Skip to navigation
      </a>
    </div>
  );
}
```

### ARIA Labels

```tsx
// Icon-only buttons MUST have labels
<Button 
  icon={<DeleteOutlined />} 
  aria-label="Delete user"
/>

// Custom interactive elements
<div
  role="button"
  tabIndex={0}
  aria-pressed={isPressed}
  onClick={handleClick}
  onKeyDown={(e) => e.key === 'Enter' && handleClick()}
>
  Toggle
</div>
```

### Live Regions

```tsx
import { Alert } from 'antd';

// Status announcements
<div aria-live="polite" aria-atomic="true">
  {statusMessage && <Alert message={statusMessage} />}
</div>

// Important alerts
<div aria-live="assertive" aria-atomic="true">
  {errorMessage && <Alert type="error" message={errorMessage} />}
</div>
```

## Keyboard Navigation Checklist

| Feature | Implementation |
|---------|---------------|
| Tab order | Logical, top-to-bottom, left-to-right |
| Focus visible | Clear focus indicator (outline) |
| Escape key | Close modals, drawers, dropdowns |
| Enter/Space | Activate buttons, links, toggles |
| Arrow keys | Navigate within components (menu, tabs, radio) |
| Home/End | Jump to start/end of lists |
| Trap focus | Modal/dialog focus stays inside |
| Return focus | After modal closes, focus returns to trigger |

## Screen Reader Checklist

- [ ] All images have meaningful `alt` text
- [ ] Icon-only buttons have `aria-label`
- [ ] Form inputs have associated labels
- [ ] Required fields are marked (`aria-required` or `required`)
- [ ] Error messages linked via `aria-describedby`
- [ ] Page title updates on route change
- [ ] Dynamic content announced via live regions
- [ ] Tables have proper headers (`scope` or `headers`)

## Color & Contrast

- Minimum contrast ratio: **4.5:1** for normal text
- Minimum contrast ratio: **3:1** for large text (18px+)
- Don't rely on color alone to convey information
- Test with color blindness simulators

## Reduced Motion

```tsx
const prefersReducedMotion = 
  window.matchMedia('(prefers-reduced-motion: reduce)').matches;

// Disable animations for users who prefer reduced motion
const transition = prefersReducedMotion ? 'none' : 'all 0.3s';
```

## Accessibility Testing

### Automated Tools

- **axe DevTools**: Browser extension
- **Lighthouse**: Built into Chrome DevTools
- **ESLint plugin**: `eslint-plugin-jsx-a11y`

### Manual Testing

1. Keyboard-only navigation (no mouse)
2. Screen reader testing (NVDA, VoiceOver, JAWS)
3. Zoom to 200%, 400%
4. High contrast mode

## Do / Don't

| Do | Don't |
|----|-------|
| Test with keyboard only | Assume mouse users only |
| Provide visible focus indicators | Remove outlines with `outline: none` |
| Use semantic HTML | Replace buttons with divs |
| Write descriptive link text | Use "click here" links |
| Label all form inputs | Rely on placeholder text |
| Announce dynamic changes | Update content silently |

## Minimal Code Snippet

```tsx
import { useRef, useEffect, useState } from 'react';
import { 
  Button, Modal, Form, Input, Alert, 
  Switch, Select, Table, Space 
} from 'antd';

// Accessible Modal with focus management
export function AccessibleModal() {
  const [open, setOpen] = useState(false);
  const okButtonRef = useRef<HTMLButtonElement>(null);

  useEffect(() => {
    if (open) {
      // Focus first focusable element when modal opens
      setTimeout(() => okButtonRef.current?.focus(), 100);
    }
  }, [open]);

  return (
    <>
      <Button onClick={() => setOpen(true)}>Open Modal</Button>
      
      <Modal
        title="Accessible Modal"
        open={open}
        onCancel={() => setOpen(false)}
        footer={[
          <Button key="cancel" onClick={() => setOpen(false)}>
            Cancel
          </Button>,
          <Button 
            key="ok" 
            type="primary" 
            ref={okButtonRef}
            onClick={() => setOpen(false)}
          >
            OK
          </Button>,
        ]}
        destroyOnClose
      >
        <p>This modal properly manages focus.</p>
      </Modal>
    </>
  );
}

// Accessible Form with error announcements
export function AccessibleForm() {
  const [form] = Form.useForm();
  const [error, setError] = useState<string | null>(null);
  const errorRef = useRef<HTMLDivElement>(null);

  const onFinish = (values: any) => {
    console.log(values);
    setError(null);
  };

  const onFinishFailed = () => {
    setError('Please fix the errors below');
    // Announce error to screen readers
    errorRef.current?.focus();
  };

  return (
    <Form
      form={form}
      onFinish={onFinish}
      onFinishFailed={onFinishFailed}
      layout="vertical"
    >
      {error && (
        <div ref={errorRef} tabIndex={-1} aria-live="assertive">
          <Alert type="error" message={error} style={{ marginBottom: 16 }} />
        </div>
      )}

      <Form.Item
        label="Email"
        name="email"
        rules={[
          { required: true, message: 'Email is required' },
          { type: 'email', message: 'Enter a valid email' },
        ]}
      >
        <Input type="email" autoComplete="email" />
      </Form.Item>

      <Form.Item
        label="Role"
        name="role"
        rules={[{ required: true, message: 'Please select a role' }]}
      >
        <Select placeholder="Select role">
          <Select.Option value="admin">Administrator</Select.Option>
          <Select.Option value="user">User</Select.Option>
        </Select>
      </Form.Item>

      <Form.Item name="newsletter" valuePropName="checked">
        <Switch aria-label="Subscribe to newsletter" />
      </Form.Item>

      <Form.Item>
        <Button type="primary" htmlType="submit">Submit</Button>
      </Form.Item>
    </Form>
  );
}
```

### protocols/DECISIONS.md

# DECISIONS (LLM-FIRST)

## PURPOSE
Hard rules that keep generated Ant Design UIs consistent across pages.

## GLOBAL RULES (MUST)
1) React + TypeScript only.
2) Ant Design v5.
3) Prefer `antd` primitives over custom UI.
4) All API calls go through ONE wrapper (`apiClient`).
5) No silent failures. Every failure triggers a UI error surface.
6) No uncontrolled forms.

## STATE + DATA RULES
- Use React Query (preferred) OR a single local state pattern, but be consistent in one project.
- For lists: server pagination by default.
- For mutations: show optimistic UI ONLY if explicitly requested.

## CRUD CANONICAL PATTERN
- List page = Filters + Table + Actions.
- Create/Edit = Drawer with Form.
- Delete = Popconfirm.

## UX RULES
- Loading:
  - list: show table loading state + disable actions
  - form submit: show button loading + prevent double submit
- Empty state:
  - show `Empty` component, keep filters visible
- Errors:
  - list load error => `Alert` with retry
  - mutation error => `notification.error`
- Success:
  - mutation success => `message.success`

## ROUTING + LAYOUT RULES
- Layout: `Layout` with `Sider` + `Header` + `Content`.
- Page padding: 24.
- Page header: title + primary action on the right.

## THEMING RULES
- Use `ConfigProvider`.
- Support light/dark toggle if starter has it.
- Use tokens (no hard-coded colors unless in tokens).

## SECURITY / RBAC RULES
- If RBAC is enabled:
  - Menu items are derived from permissions.
  - Route guard redirects to a stable "not authorized" page.

## DO NOT DO (MUST NOT)
- Do not commit `node_modules/`.
- Do not commit build output (`dist/`).
- Do not mention "LLM" in user-facing UI copy.

### protocols/OUTPUT_CONTRACT.md

# OUTPUT_CONTRACT (LLM-FIRST)

## PURPOSE
When an LLM generates a UI using this repo as a framework, the output must be machine-executable and self-checking.

## REQUIRED OUTPUT SHAPE (MUST)
The LLM output MUST include:
1) `FILE_TREE` section (deterministic order)
2) `FILES` section with full file contents
3) `RUN` section with commands
4) `ASSUMPTIONS` section listing ONLY what was assumed

## FILE_TREE
- Show paths relative to project root.
- Must include all files mentioned later.

## FILES
- For each file, print full content.
- No placeholders like "...".
- No omitted blocks.

## RUN
- Must include exact commands for install + dev + build.
- If env vars are needed: list them with safe placeholders.

## ASSUMPTIONS
- If assumptions exist, the LLM MUST stop and ask for confirmation.

## MINIMUM QUALITY GATES (MUST)
- TypeScript compiles.
- `npm run build` succeeds.
- No unused imports.
- No dead code paths.

### protocols/UI_SPEC.md

# UI_SPEC (LLM-FIRST)

## PURPOSE
Define a UI as DATA. The LLM MUST generate React + Ant Design code from this spec.

## RULES (MUST)
- Treat this file as the source of truth.
- If a field is missing, DO NOT invent. Add a TODO block and stop.
- Prefer deterministic code patterns.
- Every generated screen MUST implement: loading, empty, error, success feedback.

## SPEC FORMAT
Use YAML. Keep keys stable.

```yaml
spec_version: 1
app:
  name: "YourApp"
  routing:
    strategy: "react-router"
  theme:
    default_mode: "light" # light|dark
    supports_toggle: true

entities:
  User:
    id_field: id
    fields:
      id: { type: "string", label: "ID", ui: { table: true, form: false } }
      name: { type: "string", label: "Name", ui: { table: true, form: true }, validation: { required: true, min: 2 } }
      email: { type: "string", label: "Email", ui: { table: true, form: true }, validation: { required: true, format: "email" } }
      status: { type: "enum", label: "Status", enum: ["active","inactive"], ui: { table: true, form: true } }

pages:
  - id: "users.list"
    kind: "crud"
    entity: "User"
    title: "Users"
    route: "/users"
    layout: "app"

    datasource:
      kind: "server"
      operations:
        list: { method: "GET", path: "/api/users" }
        create: { method: "POST", path: "/api/users" }
        update: { method: "PUT", path: "/api/users/:id" }
        delete: { method: "DELETE", path: "/api/users/:id" }

    crud:
      list:
        pagination: { mode: "server", page_param: "page", page_size_param: "pageSize" }
        sorting: { mode: "server", sort_param: "sort", order_param: "order" }
        filters:
          - { field: "q", type: "string", label: "Search" }
          - { field: "status", type: "enum", label: "Status", enum: ["active","inactive"] }

      form:
        mode: "drawer" # drawer|modal|page
        fields_order: ["name","email","status"]

      permissions:
        can_read: true
        can_create: true
        can_update: true
        can_delete: true

contracts:
  api:
    list_response:
      items_key: "items"   # e.g. { items: [], total: 123 }
      total_key: "total"
      id_key: "id"

  ui:
    notifications:
      success: "antd.message"
      error: "antd.notification"

notes:
  - "Add more pages and entities as needed"
```

## REQUIRED OUTPUTS (when generating code)
The LLM MUST output:
- File tree
- Each file content
- Exact imports (no pseudo-imports)
- No omitted code sections

## VALIDATION CHECKLIST (MUST)
- [ ] No missing keys vs spec
- [ ] All CRUD operations wired
- [ ] Server pagination + filters implemented
- [ ] Loading/empty/error states
- [ ] Form validation matches spec
- [ ] Success and error notifications

### references/components.md

# Ant Design React — Page Recipes

## CRUD List (Table + Filters + Modal)

### Layout skeleton
- Title row: `Typography.Title` + `Button type=primary`
- Filters: `Form layout="inline"` (or `vertical` if complex)
- Table: `Table` with server-side pagination

### Components
- `Form`, `Input`, `Select`, `DatePicker`, `Button`, `Table`, `Modal`, `Popconfirm`, `Space`

### Key tips
- Always set `rowKey`
- Keep actions in a right-aligned column
- Use `message.success/error` after mutations

## Settings Page (Card + Form)

### Components
- `Card`, `Form`, `Input`, `Switch`, `Divider`, `Typography`

### Key tips
- Split into sections with `Divider`
- Keep save button sticky if page is long

## Wizard (Steps)

### Components
- `Steps`, `Form`, `Button`, `Card`

### Key tips
- Validate per step using `form.validateFields()`
- Persist step data in state

## Feedback / Empty / Loading
- Loading: `Spin` or skeletons
- Empty: `Empty`
- Errors: `Alert`, `message`, `notification`

### references/tokens.md

# Ant Design v5 Tokens Cookbook

Ant Design v5 theme is built on **design tokens**.

## 1) Where tokens live
- Global: `ConfigProvider theme.token`
- Per-component: `ConfigProvider theme.components.<ComponentName>`

```tsx
<ConfigProvider
  theme={{
    token: {
      colorPrimary: '#1677ff',
      borderRadius: 10,
      fontSize: 14,
    },
    components: {
      Button: { controlHeight: 40 },
      Layout: { headerBg: '#ffffff' },
    },
  }}
/>
```

## 2) Tokens you usually want first (pragmatic)
Start small. In 80% of apps, these are enough:
- `colorPrimary`
- `colorSuccess`, `colorWarning`, `colorError` (optional)
- `borderRadius`
- `fontFamily`, `fontSize`

## 3) Dark mode
Use algorithm + keep your brand `colorPrimary`:

```tsx
import { theme } from 'antd';

const isDark = true;

<ConfigProvider
  theme={{
    algorithm: isDark ? theme.darkAlgorithm : theme.defaultAlgorithm,
    token: { colorPrimary: '#7c3aed' },
  }}
/>
```

## 4) Component overrides examples

### Button
```tsx
components: {
  Button: {
    controlHeight: 40,
    borderRadius: 10,
  },
}
```

### Table
```tsx
components: {
  Table: {
    headerBg: '#fafafa',
    headerColor: '#111827',
    rowHoverBg: '#f3f4f6',
  },
}
```

### Layout
```tsx
components: {
  Layout: {
    headerBg: '#ffffff',
    siderBg: '#0b1220',
    bodyBg: '#f7f8fa',
  },
}
```

## 5) Old AntD v4 theming (Less variables)
If you find docs about `modifyVars` / Less variables, that's mainly AntD v4 era.
For v5, prefer `ConfigProvider` tokens.

If the project is v4, stop and decide:
- upgrade to v5
- or keep v4 theming via Less (webpack/vite plugin)

### starter/README.md

# Starter (for LLMs) — Vite + React + Ant Design v5 + Tokens

This is a runnable starter project skeleton intended to be copied into a new app.

## LLM usage protocol
1) Copy the whole `starter/` directory into a new repo root.
2) Run install/build commands.
3) Change `src/theme.ts` tokens first.

## Commands
```bash
npm i
npm run dev
```

## Files
- `src/theme.ts` — single source of truth for tokens + dark mode algorithm
- `src/AppProviders.tsx` — wraps `ConfigProvider`
- `src/pages/UsersPage.tsx` — CRUD demo route (Table + Drawer + Form)

## Constraints
- Uses Ant Design v5 token theming via `ConfigProvider`.
- Keep UI patterns consistent with `ant_design_skill` recipes.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "felipeoff",
  "slug": "ant-design-skill",
  "displayName": "Ant Design Skill",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770391982970,
    "commit": "https://github.com/openclaw/skills/commit/78e909574a0c736e81ff7179e3535dd1b5cea61d"
  },
  "history": []
}
```

### examples/crud-users/UsersPage.tsx

```typescript
import React, { useEffect, useMemo, useState } from 'react';
import {
  Button,
  Card,
  Col,
  Drawer,
  Form,
  Input,
  message,
  Popconfirm,
  Row,
  Select,
  Space,
  Switch,
  Table,
  Tag,
  Typography,
} from 'antd';
import type { ColumnsType, TablePaginationConfig } from 'antd/es/table';
import { createUser, deleteUser, listUsers, updateUser } from './mockServer';
import type { UpsertUserInput, User, UserListFilters } from './types';

export function UsersPage() {
  const [filtersForm] = Form.useForm<UserListFilters>();
  const [editForm] = Form.useForm<UpsertUserInput>();

  const [filters, setFilters] = useState<UserListFilters>({ active: 'all' });
  const [page, setPage] = useState(1);
  const [pageSize, setPageSize] = useState(10);

  const [loading, setLoading] = useState(false);
  const [items, setItems] = useState<User[]>([]);
  const [total, setTotal] = useState(0);

  const [drawerOpen, setDrawerOpen] = useState(false);
  const [editing, setEditing] = useState<User | null>(null);
  const drawerTitle = editing ? 'Editar usuário' : 'Novo usuário';

  const columns: ColumnsType<User> = useMemo(
    () => [
      {
        title: 'Nome',
        dataIndex: 'name',
        key: 'name',
        render: (v: string) => <Typography.Text strong>{v}</Typography.Text>,
      },
      {
        title: 'Email',
        dataIndex: 'email',
        key: 'email',
        render: (v: string) => <Typography.Text type="secondary">{v}</Typography.Text>,
      },
      {
        title: 'Role',
        dataIndex: 'role',
        key: 'role',
        render: (role: User['role']) => (
          <Tag color={role === 'admin' ? 'geekblue' : 'default'}>{role}</Tag>
        ),
        width: 120,
      },
      {
        title: 'Status',
        dataIndex: 'active',
        key: 'active',
        render: (active: boolean) => (
          <Tag color={active ? 'green' : 'red'}>{active ? 'Ativo' : 'Inativo'}</Tag>
        ),
        width: 120,
      },
      {
        title: 'Ações',
        key: 'actions',
        width: 160,
        render: (_: any, row: User) => (
          <Space size="middle">
            <Button size="small" onClick={() => openEdit(row)}>
              Editar
            </Button>
            <Popconfirm
              title="Excluir usuário?"
              description="Essa ação não pode ser desfeita."
              okText="Excluir"
              cancelText="Cancelar"
              onConfirm={() => onDelete(row)}
            >
              <Button danger size="small">
                Excluir
              </Button>
            </Popconfirm>
          </Space>
        ),
      },
    ],
    []
  );

  async function refresh() {
    setLoading(true);
    try {
      const res = await listUsers({ page, pageSize, filters });
      setItems(res.items);
      setTotal(res.total);
    } catch (e: any) {
      message.error(e?.message || 'Erro ao carregar usuários');
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    refresh();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [page, pageSize, filters]);

  function applyFilters(values: UserListFilters) {
    const normalized: UserListFilters = {
      q: values.q?.trim() || undefined,
      role: values.role || undefined,
      active: values.active ?? 'all',
    };
    setPage(1);
    setFilters(normalized);
  }

  function clearFilters() {
    filtersForm.resetFields();
    applyFilters({ active: 'all' });
  }

  function openCreate() {
    setEditing(null);
    editForm.resetFields();
    editForm.setFieldsValue({ role: 'user', active: true, name: '', email: '' });
    setDrawerOpen(true);
  }

  function openEdit(user: User) {
    setEditing(user);
    editForm.setFieldsValue({
      name: user.name,
      email: user.email,
      role: user.role,
      active: user.active,
    });
    setDrawerOpen(true);
  }

  async function onSave() {
    try {
      const values = await editForm.validateFields();
      if (editing) {
        await updateUser(editing.id, values);
        message.success('Usuário atualizado');
      } else {
        await createUser(values);
        message.success('Usuário criado');
      }
      setDrawerOpen(false);
      setEditing(null);
      await refresh();
    } catch (e: any) {
      if (e?.errorFields) return; // validation
      message.error(e?.message || 'Erro ao salvar');
    }
  }

  async function onDelete(user: User) {
    try {
      await deleteUser(user.id);
      message.success('Usuário excluído');
      await refresh();
    } catch (e: any) {
      message.error(e?.message || 'Erro ao excluir');
    }
  }

  const pagination: TablePaginationConfig = {
    current: page,
    pageSize,
    total,
    showSizeChanger: true,
    pageSizeOptions: [10, 20, 50],
    onChange: (p, ps) => {
      setPage(p);
      setPageSize(ps);
    },
    showTotal: (t) => `${t} itens`,
  };

  return (
    <div style={{ padding: 24, maxWidth: 1200, margin: '0 auto' }}>
      <Row align="middle" justify="space-between" style={{ marginBottom: 16 }}>
        <Col>
          <Typography.Title level={3} style={{ margin: 0 }}>
            Usuários
          </Typography.Title>
          <Typography.Text type="secondary">
            Exemplo de CRUD com Table + Drawer + Form
          </Typography.Text>
        </Col>
        <Col>
          <Button type="primary" onClick={openCreate}>
            Novo usuário
          </Button>
        </Col>
      </Row>

      <Card style={{ marginBottom: 16 }}>
        <Form
          form={filtersForm}
          layout="inline"
          initialValues={{ active: 'all' }}
          onFinish={applyFilters}
        >
          <Form.Item name="q">
            <Input placeholder="Buscar por nome ou email" allowClear style={{ width: 260 }} />
          </Form.Item>

          <Form.Item name="role">
            <Select
              placeholder="Role"
              allowClear
              style={{ width: 160 }}
              options={[
                { value: 'admin', label: 'admin' },
                { value: 'user', label: 'user' },
              ]}
            />
          </Form.Item>

          <Form.Item name="active">
            <Select
              style={{ width: 160 }}
              options={[
                { value: 'all', label: 'Todos' },
                { value: true, label: 'Ativos' },
                { value: false, label: 'Inativos' },
              ]}
            />
          </Form.Item>

          <Form.Item>
            <Space>
              <Button type="primary" htmlType="submit">
                Filtrar
              </Button>
              <Button onClick={clearFilters}>Limpar</Button>
            </Space>
          </Form.Item>
        </Form>
      </Card>

      <Card>
        <Table
          rowKey="id"
          loading={loading}
          columns={columns}
          dataSource={items}
          pagination={pagination}
        />
      </Card>

      <Drawer
        title={drawerTitle}
        open={drawerOpen}
        onClose={() => setDrawerOpen(false)}
        width={420}
        extra={
          <Space>
            <Button onClick={() => setDrawerOpen(false)}>Cancelar</Button>
            <Button type="primary" onClick={onSave}>
              Salvar
            </Button>
          </Space>
        }
      >
        <Form form={editForm} layout="vertical">
          <Form.Item
            label="Nome"
            name="name"
            rules={[{ required: true, message: 'Informe o nome' }, { min: 2 }]}
          >
            <Input placeholder="Nome" />
          </Form.Item>

          <Form.Item
            label="Email"
            name="email"
            rules={[
              { required: true, message: 'Informe o email' },
              { type: 'email', message: 'Email inválido' },
            ]}
          >
            <Input placeholder="email@exemplo.com" />
          </Form.Item>

          <Row gutter={12}>
            <Col span={12}>
              <Form.Item label="Role" name="role" rules={[{ required: true }]}
              >
                <Select
                  options={[
                    { value: 'admin', label: 'admin' },
                    { value: 'user', label: 'user' },
                  ]}
                />
              </Form.Item>
            </Col>
            <Col span={12}>
              <Form.Item label="Ativo" name="active" valuePropName="checked">
                <Switch />
              </Form.Item>
            </Col>
          </Row>
        </Form>
      </Drawer>
    </div>
  );
}

export default UsersPage;
```

### examples/crud-users/mockServer.ts

```typescript
import { ListUsersParams, Paginated, UpsertUserInput, User } from './types';

function uuid() {
  return `u_${Math.random().toString(16).slice(2)}_${Date.now()}`;
}

const db: User[] = Array.from({ length: 57 }).map((_, i) => {
  const role: User['role'] = i % 9 === 0 ? 'admin' : 'user';
  return {
    id: uuid(),
    name: `User ${i + 1}`,
    email: `user${i + 1}@example.com`,
    role,
    active: i % 7 !== 0,
    createdAt: new Date(Date.now() - i * 86400000).toISOString(),
  };
});

function delay(ms: number) {
  return new Promise((r) => setTimeout(r, ms));
}

export async function listUsers(params: ListUsersParams): Promise<Paginated<User>> {
  await delay(350);
  const { page, pageSize, filters } = params;

  let items = [...db];

  if (filters.q) {
    const q = filters.q.toLowerCase();
    items = items.filter((u) => u.name.toLowerCase().includes(q) || u.email.toLowerCase().includes(q));
  }

  if (filters.role) {
    items = items.filter((u) => u.role === filters.role);
  }

  if (filters.active !== undefined && filters.active !== 'all') {
    items = items.filter((u) => u.active === filters.active);
  }

  const total = items.length;

  // sort newest first
  items.sort((a, b) => b.createdAt.localeCompare(a.createdAt));

  const start = (page - 1) * pageSize;
  const paged = items.slice(start, start + pageSize);

  return { items: paged, total };
}

export async function createUser(input: UpsertUserInput): Promise<User> {
  await delay(250);
  const user: User = {
    id: uuid(),
    createdAt: new Date().toISOString(),
    ...input,
  };
  db.unshift(user);
  return user;
}

export async function updateUser(id: string, input: UpsertUserInput): Promise<User> {
  await delay(250);
  const idx = db.findIndex((u) => u.id === id);
  if (idx === -1) throw new Error('User not found');
  db[idx] = { ...db[idx], ...input };
  return db[idx];
}

export async function deleteUser(id: string): Promise<void> {
  await delay(200);
  const idx = db.findIndex((u) => u.id === id);
  if (idx === -1) throw new Error('User not found');
  db.splice(idx, 1);
}
```

### examples/crud-users/types.ts

```typescript
export type User = {
  id: string;
  name: string;
  email: string;
  role: 'admin' | 'user';
  active: boolean;
  createdAt: string; // ISO
};

export type UserListFilters = {
  q?: string;
  role?: User['role'];
  active?: boolean | 'all';
};

export type Paginated<T> = {
  items: T[];
  total: number;
};

export type ListUsersParams = {
  page: number;
  pageSize: number;
  filters: UserListFilters;
};

export type UpsertUserInput = {
  name: string;
  email: string;
  role: User['role'];
  active: boolean;
};
```

### starter/index.html

```html
<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>AntD Starter</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>
```

### starter/package.json

```json
{
  "name": "antd-starter",
  "private": true,
  "version": "0.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc -b && vite build",
    "preview": "vite preview"
  },
  "dependencies": {
    "antd": "^5.0.0",
    "react": "^18.3.1",
    "react-dom": "^18.3.1"
  },
  "devDependencies": {
    "@types/react": "^18.3.12",
    "@types/react-dom": "^18.3.1",
    "@vitejs/plugin-react": "^4.3.4",
    "typescript": "^5.6.3",
    "vite": "^5.4.10"
  }
}
```

### starter/src/App.tsx

```typescript
import React from 'react';
import { AppProviders } from './AppProviders';
import UsersPage from './pages/UsersPage';

export function App() {
  return (
    <AppProviders>
      <UsersPage />
    </AppProviders>
  );
}
```

### starter/src/AppProviders.tsx

```typescript
import React, { useMemo, useState } from 'react';
import { ConfigProvider, Layout, Switch, Typography } from 'antd';
import { getAntdTheme, ThemeMode } from './theme';

export function AppProviders({ children }: { children: React.ReactNode }) {
  const [mode, setMode] = useState<ThemeMode>('light');

  const antdTheme = useMemo(() => getAntdTheme(mode), [mode]);

  return (
    <ConfigProvider theme={antdTheme}>
      <Layout style={{ minHeight: '100vh' }}>
        <Layout.Header
          style={{
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between',
          }}
        >
          <Typography.Text style={{ color: '#fff', fontWeight: 600 }}>
            AntD Starter
          </Typography.Text>
          <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
            <Typography.Text style={{ color: '#fff' }}>Dark</Typography.Text>
            <Switch checked={mode === 'dark'} onChange={(v) => setMode(v ? 'dark' : 'light')} />
          </div>
        </Layout.Header>
        <Layout.Content>{children}</Layout.Content>
      </Layout>
    </ConfigProvider>
  );
}
```

### starter/src/main.tsx

```typescript
import React from 'react';
import ReactDOM from 'react-dom/client';
import 'antd/dist/reset.css';
import { App } from './App';

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);
```

### starter/src/pages/UsersPage.tsx

```typescript
import React, { useEffect, useMemo, useState } from 'react';
import {
  Button,
  Card,
  Col,
  Drawer,
  Form,
  Input,
  message,
  Popconfirm,
  Row,
  Select,
  Space,
  Switch,
  Table,
  Tag,
  Typography,
} from 'antd';
import type { ColumnsType, TablePaginationConfig } from 'antd/es/table';
import { createUser, deleteUser, listUsers, updateUser } from './mockServer';
import type { UpsertUserInput, User, UserListFilters } from './types';

export function UsersPage() {
  const [filtersForm] = Form.useForm<UserListFilters>();
  const [editForm] = Form.useForm<UpsertUserInput>();

  const [filters, setFilters] = useState<UserListFilters>({ active: 'all' });
  const [page, setPage] = useState(1);
  const [pageSize, setPageSize] = useState(10);

  const [loading, setLoading] = useState(false);
  const [items, setItems] = useState<User[]>([]);
  const [total, setTotal] = useState(0);

  const [drawerOpen, setDrawerOpen] = useState(false);
  const [editing, setEditing] = useState<User | null>(null);
  const drawerTitle = editing ? 'Editar usuário' : 'Novo usuário';

  const columns: ColumnsType<User> = useMemo(
    () => [
      {
        title: 'Nome',
        dataIndex: 'name',
        key: 'name',
        render: (v: string) => <Typography.Text strong>{v}</Typography.Text>,
      },
      {
        title: 'Email',
        dataIndex: 'email',
        key: 'email',
        render: (v: string) => <Typography.Text type="secondary">{v}</Typography.Text>,
      },
      {
        title: 'Role',
        dataIndex: 'role',
        key: 'role',
        render: (role: User['role']) => (
          <Tag color={role === 'admin' ? 'geekblue' : 'default'}>{role}</Tag>
        ),
        width: 120,
      },
      {
        title: 'Status',
        dataIndex: 'active',
        key: 'active',
        render: (active: boolean) => (
          <Tag color={active ? 'green' : 'red'}>{active ? 'Ativo' : 'Inativo'}</Tag>
        ),
        width: 120,
      },
      {
        title: 'Ações',
        key: 'actions',
        width: 160,
        render: (_: any, row: User) => (
          <Space size="middle">
            <Button size="small" onClick={() => openEdit(row)}>
              Editar
            </Button>
            <Popconfirm
              title="Excluir usuário?"
              description="Essa ação não pode ser desfeita."
              okText="Excluir"
              cancelText="Cancelar"
              onConfirm={() => onDelete(row)}
            >
              <Button danger size="small">
                Excluir
              </Button>
            </Popconfirm>
          </Space>
        ),
      },
    ],
    []
  );

  async function refresh() {
    setLoading(true);
    try {
      const res = await listUsers({ page, pageSize, filters });
      setItems(res.items);
      setTotal(res.total);
    } catch (e: any) {
      message.error(e?.message || 'Erro ao carregar usuários');
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    refresh();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [page, pageSize, filters]);

  function applyFilters(values: UserListFilters) {
    const normalized: UserListFilters = {
      q: values.q?.trim() || undefined,
      role: values.role || undefined,
      active: values.active ?? 'all',
    };
    setPage(1);
    setFilters(normalized);
  }

  function clearFilters() {
    filtersForm.resetFields();
    applyFilters({ active: 'all' });
  }

  function openCreate() {
    setEditing(null);
    editForm.resetFields();
    editForm.setFieldsValue({ role: 'user', active: true, name: '', email: '' });
    setDrawerOpen(true);
  }

  function openEdit(user: User) {
    setEditing(user);
    editForm.setFieldsValue({
      name: user.name,
      email: user.email,
      role: user.role,
      active: user.active,
    });
    setDrawerOpen(true);
  }

  async function onSave() {
    try {
      const values = await editForm.validateFields();
      if (editing) {
        await updateUser(editing.id, values);
        message.success('Usuário atualizado');
      } else {
        await createUser(values);
        message.success('Usuário criado');
      }
      setDrawerOpen(false);
      setEditing(null);
      await refresh();
    } catch (e: any) {
      if (e?.errorFields) return; // validation
      message.error(e?.message || 'Erro ao salvar');
    }
  }

  async function onDelete(user: User) {
    try {
      await deleteUser(user.id);
      message.success('Usuário excluído');
      await refresh();
    } catch (e: any) {
      message.error(e?.message || 'Erro ao excluir');
    }
  }

  const pagination: TablePaginationConfig = {
    current: page,
    pageSize,
    total,
    showSizeChanger: true,
    pageSizeOptions: [10, 20, 50],
    onChange: (p, ps) => {
      setPage(p);
      setPageSize(ps);
    },
    showTotal: (t) => `${t} itens`,
  };

  return (
    <div style={{ padding: 24, maxWidth: 1200, margin: '0 auto' }}>
      <Row align="middle" justify="space-between" style={{ marginBottom: 16 }}>
        <Col>
          <Typography.Title level={3} style={{ margin: 0 }}>
            Usuários
          </Typography.Title>
          <Typography.Text type="secondary">
            Exemplo de CRUD com Table + Drawer + Form
          </Typography.Text>
        </Col>
        <Col>
          <Button type="primary" onClick={openCreate}>
            Novo usuário
          </Button>
        </Col>
      </Row>

      <Card style={{ marginBottom: 16 }}>
        <Form
          form={filtersForm}
          layout="inline"
          initialValues={{ active: 'all' }}
          onFinish={applyFilters}
        >
          <Form.Item name="q">
            <Input placeholder="Buscar por nome ou email" allowClear style={{ width: 260 }} />
          </Form.Item>

          <Form.Item name="role">
            <Select
              placeholder="Role"
              allowClear
              style={{ width: 160 }}
              options={[
                { value: 'admin', label: 'admin' },
                { value: 'user', label: 'user' },
              ]}
            />
          </Form.Item>

          <Form.Item name="active">
            <Select
              style={{ width: 160 }}
              options={[
                { value: 'all', label: 'Todos' },
                { value: true, label: 'Ativos' },
                { value: false, label: 'Inativos' },
              ]}
            />
          </Form.Item>

          <Form.Item>
            <Space>
              <Button type="primary" htmlType="submit">
                Filtrar
              </Button>
              <Button onClick={clearFilters}>Limpar</Button>
            </Space>
          </Form.Item>
        </Form>
      </Card>

      <Card>
        <Table
          rowKey="id"
          loading={loading}
          columns={columns}
          dataSource={items}
          pagination={pagination}
        />
      </Card>

      <Drawer
        title={drawerTitle}
        open={drawerOpen}
        onClose={() => setDrawerOpen(false)}
        width={420}
        extra={
          <Space>
            <Button onClick={() => setDrawerOpen(false)}>Cancelar</Button>
            <Button type="primary" onClick={onSave}>
              Salvar
            </Button>
          </Space>
        }
      >
        <Form form={editForm} layout="vertical">
          <Form.Item
            label="Nome"
            name="name"
            rules={[{ required: true, message: 'Informe o nome' }, { min: 2 }]}
          >
            <Input placeholder="Nome" />
          </Form.Item>

          <Form.Item
            label="Email"
            name="email"
            rules={[
              { required: true, message: 'Informe o email' },
              { type: 'email', message: 'Email inválido' },
            ]}
          >
            <Input placeholder="email@exemplo.com" />
          </Form.Item>

          <Row gutter={12}>
            <Col span={12}>
              <Form.Item label="Role" name="role" rules={[{ required: true }]}
              >
                <Select
                  options={[
                    { value: 'admin', label: 'admin' },
                    { value: 'user', label: 'user' },
                  ]}
                />
              </Form.Item>
            </Col>
            <Col span={12}>
              <Form.Item label="Ativo" name="active" valuePropName="checked">
                <Switch />
              </Form.Item>
            </Col>
          </Row>
        </Form>
      </Drawer>
    </div>
  );
}

export default UsersPage;
```

### starter/src/pages/mockServer.ts

```typescript
import { ListUsersParams, Paginated, UpsertUserInput, User } from './types';

function uuid() {
  return `u_${Math.random().toString(16).slice(2)}_${Date.now()}`;
}

const db: User[] = Array.from({ length: 57 }).map((_, i) => {
  const role: User['role'] = i % 9 === 0 ? 'admin' : 'user';
  return {
    id: uuid(),
    name: `User ${i + 1}`,
    email: `user${i + 1}@example.com`,
    role,
    active: i % 7 !== 0,
    createdAt: new Date(Date.now() - i * 86400000).toISOString(),
  };
});

function delay(ms: number) {
  return new Promise((r) => setTimeout(r, ms));
}

export async function listUsers(params: ListUsersParams): Promise<Paginated<User>> {
  await delay(350);
  const { page, pageSize, filters } = params;

  let items = [...db];

  if (filters.q) {
    const q = filters.q.toLowerCase();
    items = items.filter((u) => u.name.toLowerCase().includes(q) || u.email.toLowerCase().includes(q));
  }

  if (filters.role) {
    items = items.filter((u) => u.role === filters.role);
  }

  if (filters.active !== undefined && filters.active !== 'all') {
    items = items.filter((u) => u.active === filters.active);
  }

  const total = items.length;

  // sort newest first
  items.sort((a, b) => b.createdAt.localeCompare(a.createdAt));

  const start = (page - 1) * pageSize;
  const paged = items.slice(start, start + pageSize);

  return { items: paged, total };
}

export async function createUser(input: UpsertUserInput): Promise<User> {
  await delay(250);
  const user: User = {
    id: uuid(),
    createdAt: new Date().toISOString(),
    ...input,
  };
  db.unshift(user);
  return user;
}

export async function updateUser(id: string, input: UpsertUserInput): Promise<User> {
  await delay(250);
  const idx = db.findIndex((u) => u.id === id);
  if (idx === -1) throw new Error('User not found');
  db[idx] = { ...db[idx], ...input };
  return db[idx];
}

export async function deleteUser(id: string): Promise<void> {
  await delay(200);
  const idx = db.findIndex((u) => u.id === id);
  if (idx === -1) throw new Error('User not found');
  db.splice(idx, 1);
}
```

### starter/src/pages/types.ts

```typescript
export type User = {
  id: string;
  name: string;
  email: string;
  role: 'admin' | 'user';
  active: boolean;
  createdAt: string; // ISO
};

export type UserListFilters = {
  q?: string;
  role?: User['role'];
  active?: boolean | 'all';
};

export type Paginated<T> = {
  items: T[];
  total: number;
};

export type ListUsersParams = {
  page: number;
  pageSize: number;
  filters: UserListFilters;
};

export type UpsertUserInput = {
  name: string;
  email: string;
  role: User['role'];
  active: boolean;
};
```

### starter/src/theme.ts

```typescript
import { theme } from 'antd';

export type ThemeMode = 'light' | 'dark';

export function getAntdTheme(mode: ThemeMode) {
  const isDark = mode === 'dark';

  return {
    algorithm: isDark ? theme.darkAlgorithm : theme.defaultAlgorithm,
    token: {
      // === brand tokens (start here) ===
      colorPrimary: '#1677ff',
      borderRadius: 10,
      fontSize: 14,
      // Optional:
      // fontFamily: 'Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif',
    },
    components: {
      Button: { controlHeight: 40 },
      Layout: { headerBg: '#ffffff' },
      Table: { headerBg: '#fafafa' },
    },
  } as const;
}
```

### starter/tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "useDefineForClassFields": true,
    "lib": ["ES2022", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "skipLibCheck": true,

    "moduleResolution": "Bundler",
    "resolveJsonModule": true,
    "isolatedModules": true,
    "noEmit": true,
    "jsx": "react-jsx",

    "strict": true,
    "types": ["vite/client"]
  },
  "include": ["src"]
}
```

### starter/vite.config.ts

```typescript
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  plugins: [react()],
});
```

