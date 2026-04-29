---
name: dioxus-framework
description: Dioxus 是一个 Rust 的全栈跨平台应用框架，支持服务端渲染、实时更新和类似 React 的组件模型。当用户需要使用 Dioxus 构建 Web 应用、创建组件、处理状态、路由、或处理数据获取时使用。
---

# Dioxus Framework

Dioxus 是一个现代 Rust Web 框架，结合了 React 的编程模型与 Rust 的性能优势。它允许你构建高性能的 Web 应用，支持服务端渲染（SSR）、实时更新和跨平台部署。

## 快速开始

### 安装依赖

```bash
# 在 Rust 项目中添加 Dioxus
cargo add dioxus --features ssr

# 使用 CLI 工具
cargo install dioxus-cli
```

### 基本项目结构

```
src/
├── main.rs           # 应用入口
├── App.rsx           # 根组件
├── components/        # 子组件目录
├── routes/            # 路由模块
├── server_fn/         # 服务端函数
└── utils/             # 工具函数
```

## 组件基础

### 定义组件

组件是使用 `#[component]` 宏定义的函数，它接受 Properties（props）并返回一个 `Element`。

```rust
use dioxus::prelude::*;

#[component]
fn DogApp(breed: String) -> Element {
    rsx! {
        div { class: "card" } {
            h2 { "Dogs of breed: {breed}" }
            ul {
                (0..3).map(|i| rsx! {
                    li { "Dog {i}" }
                })
            }
        }
    }
}
```

### Component Properties

所有组件都接受一个描述其参数的 struct。Props 需要 derive 以下 traits：

```rust
#[derive(Props, PartialEq, Clone)]
struct DogAppProps {
    breed: String,
}
```

**重要特性：**

| 特性 | 说明 |
|------|------|
| **Props** | 组件接受的参数对象 |
| **PartialEqual** | 允许部分更新 props |
| **Clone** | 允许克隆 props |
| **Memoized** | 默认 memoized，只有 props 改变时重新渲染 |

### 组件生命周期

Dioxus 组件会在以下情况下重新渲染：

1. **Props 改变**：当组件的 props 发生变化时
2. **信号变化**：当组件监听的信号更新时
3. **Scope.needs_update()**：当父组件要求更新时

**重要：** Dioxus 默认 memoized 所有组件，性能比 React 更好。

## 状态管理

### 使用 Hooks

Dioxus 提供类似 React 的 hooks 用于管理状态。

#### use_signal()

创建响应式状态：

```rust
#[component]
fn Counter() -> Element {
    let mut count = use_signal(cx, || 0);

    rsx! {
        div {
            button {
                onclick: move |_| {
                    count += 1;
                }
            } { "Increment" }
            p { "Count: {count}" }
            button {
                onclick: move |_| {
                    count -= 1;
                }
            } { "Decrement" }
        }
    }
}
```

#### use_coroutine()

运行异步操作：

```rust
#[component]
fn DataFetcher() -> Element {
    let mut data = use_signal(cx, || None::<String>);
    let loading = use_signal(cx, || false);

    use_coroutine(cx, |cx| async move {
        loading.set(true);
        // 模拟异步数据获取
        tokio::time::sleep(Duration::from_secs(2)).await;
        data.set(Some("Fetched data".to_string()));
        loading.set(false);
    });

    rsx! {
        div {
            if *loading.get() {
                p { "Loading..." }
            } else if let Some(d) = data.get() {
                p { "Data: {d}" }
            } else {
                p { "No data yet" }
            }
        }
    }
}
```

#### use_context()

访问上下文值：

```rust
#[derive(Clone, Props)]
struct ChildProps {
    value: String,
}

#[component]
fn Child(props: ChildProps) -> Element {
    rsx! { p { "Value from context: {props.value}" } }
}

#[component]
fn Parent() -> Element {
    let value = use_context(cx, || "default".to_string());
    rsx! { Child { value: value.clone() } }
}
```

### 全局状态

使用信号进行全局状态管理：

```rust
// main.rs
use dioxus::prelude::*;

fn main() {
    let theme_signal = RwSignal::new("light".to_string());
    dioxus::launch(App, (
        AppContext::new(theme_signal)
    ));
}

// App.rsx
#[component]
fn App() -> Element {
    let theme = use_context(cx);
    rsx! {
        div {
            button {
                onclick: move |_| theme.set("dark".to_string())
            } { "Dark Mode" }
            button {
                onclick: move |_| theme.set("light".to_string())
            } { "Light Mode" }
            p { "Current theme: {theme.read()}" }
        }
    }
}
```

## 路由

### 基本路由

```rust
// routes/mod.rs
use dioxus::prelude::*;
use dioxus::router::{Route, Router};

#[component]
fn Home() -> Element {
    rsx! { h1 { "Home Page" } }
}

#[component]
fn About() -> Element {
    rsx! { h1 { "About Page" } }
}

// App.rsx
#[component]
fn App() -> Element {
    rsx! {
        Router {
            Route { to: "/", Home {} }
            Route { to: "/about", About {} }
        }
    }
}
```

### 动态路由

```rust
use dioxus::router::NavLink;

rsx! {
    nav {
        ul {
            li { NavLink { to: "/" } { "Home" } }
            li { NavLink { to: "/about" } { "About" } }
        }
    }
}
```

## 表单处理

```rust
#[derive(Props, Clone)]
struct FormProps {
    on_submit: Callback<String>,
}

#[component]
fn Form(props: FormProps) -> Element {
    let mut name = use_signal(cx, || String::new());
    let mut email = use_signal(cx, || String::new());

    rsx! {
        form {
            onsubmit: move |event| {
                event.prevent_default();
                props.on_submit.call((
                    name.get().clone(),
                    email.get().clone(),
                ));
            }
        } {
            input {
                r#type: "text",
                value: "{name}",
                oninput: move |e| name.set(e.value())
            }
            input {
                r#type: "email",
                value: "{email}",
                oninput: move |e| email.set(e.value())
            }
            button { r#type: "submit" } { "Submit" }
        }
    }
}
```

## 服务端渲染（SSR）

### 启用 SSR

```rust
// main.rs
use dioxus::prelude::*;

fn main() {
    // 启用 SSR 功能
    dioxus::launch(App);
}

// server_fn/api.rs
use dioxus::prelude::*;

#[server_fn("/")]
async fn serve_home() -> String {
    // 渲染组件为字符串
    render_to_string(|cx| rsx! { App {} })
}
```

### 服务端函数（Server Functions）

```rust
use dioxus::prelude::*;

#[server_fn("/api/hello")]
async fn hello(name: String) -> String {
    format!("Hello, {}!", name)
}
```

## 数据获取

### 使用资源

```rust
#[server_fn("/api/data")]
async fn fetch_data() -> Json<Vec<String>> {
    use crate::data::fetch_from_db().await
}
```

## 常见模式

### 条件渲染

```rust
rsx! {
    div {
        if *count.get() > 0 {
            p { "Count is positive" }
        } else {
            p { "Count is zero" }
        }
    }
}
```

### 列表渲染

```rust
let items = vec!["Item 1", "Item 2", "Item 3"];

rsx! {
    ul {
        items.iter().map(|item| rsx! {
            li { key: "{item}" } { item }
        })
    }
}
```

### 组件组合

```rust
#[component]
fn Header() -> Element {
    rsx! {
        header {
            h1 { "My App" }
            nav {
                a { href: "/" } { "Home" }
                a { href: "/about" } { "About" }
            }
        }
    }
}

#[component]
fn PageLayout(content: Element) -> Element {
    rsx! {
        div { class: "layout" } {
            Header {}
            main { content }
            Footer {}
        }
    }
}
```

## 样式和资源

### CSS 模块

```rust
// 在 main.rs 或组件中导入样式
use dioxus::prelude::*;

// styles.css
.card {
    background-color: white;
    padding: 1rem;
    border-radius: 8px;
    box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}
```

### 内联样式

```rust
rsx! {
    div {
        style: "background-color: #f0f0f0; padding: 1rem;" {
            "Content"
        }
    }
}
```

### Tailwind CSS 集成

```rust
// Cargo.toml
[dependencies]
dioxus = { version = "0.7", features = ["fullstack"] }

// 在组件中使用
rsx! {
    div { class: "bg-blue-500 text-white p-4 rounded" } {
        "Styled"
    }
}
```

## 错误处理

### 错误边界

```rust
#[component]
fn ErrorBoundary() -> Element {
    rsx! {
        div {
            p { "Something went wrong!" }
            button {
                onclick: move |_| {
                    // 重试逻辑
                }
            } { "Retry" }
        }
    }
}
```

### 验证 Props

```rust
#[component]
fn ValidatedInput(props: ValidatedInputProps) -> Element {
    rsx! {
        input {
            value: "{props.value}",
            r#type: props.input_type,
            disabled: props.disabled,
        }
    }
}
```

## 性能优化

### Memoization

Dioxus 默认 memoized 所有组件。对于昂贵的计算，可以使用 `use_memo`：

```rust
use dioxus::hooks::*;

#[component]
fn ExpensiveCalculation() -> Element {
    let count = use_signal(cx, || 0);

    let result = use_memo(cx, move || {
        // 昂贵的计算
        expensive_calculation(*count)
    }, (*count));

    rsx! {
        div {
            p { "Result: {result}" }
        }
    }
}
```

### 避免不必要的重新渲染

使用 `PartialEqual` 和 `use_memo` 来最小化重新渲染。

## 测试

### 组件测试

```rust
#[cfg(test)]
mod tests {
    use super::*;
    use dioxus::prelude::*;

    #[test]
    fn test_dog_app_renders() {
        let breed = "Golden Retriever".to_string();
        let vnode = dioxus::ssr::render_to_string(|cx| rsx! {
            DogApp { breed: breed.clone() }
        });
        assert!(vnode.contains(&breed));
    }
}
```

## 部署

### 静态构建

```bash
cargo build --release
```

### 使用 Tauri 打包

```bash
cargo install tauri-cli
tauri build
```

### 使用 Docker

```dockerfile
FROM rust:1.70-slim
WORKDIR /app
COPY . .
RUN cargo build --release
CMD ["./target/release/my-app"]
```

## 参考资料

详细文档和更多示例，请参考：

- [Dioxus 文档](https://dioxuslabs.com/learn/0.7/)
- [组件参考](https://dioxuslabs.com/components)
- [GitHub](https://github.com/DioxusLabs/dioxus)
- [Discord 社区](https://discord.gg/XgGxMSkvUM)
- [Twitter](https://twitter.com/DioxusLabs)

## 常见问题

### Q: 如何处理异步操作？

A: 使用 `use_coroutine` hook 来运行异步代码并更新状态。

### Q: 如何传递数据到子组件？

A: 使用 props 传递数据，使用全局上下文管理全局状态。

### Q: 如何实现路由？

A: 使用 `dioxus::router` 提供的路由组件和 `NavLink` 进行导航。

### Q: 如何优化性能？

A: Dioxus 默认 memoized 组件，使用 `use_memo` 进行昂贵的计算。

### Q: 支持服务端渲染吗？

A: 是的，Dioxus 支持服务端渲染（SSR）和静态站点生成（SSG）。

### Q: 如何集成 API？

A: 使用服务端函数（Server Functions）或异步 hooks 来获取数据。

### Q: 支持 TypeScript 吗？

A: Dioxus 是纯 Rust 框架，但可以使用 `wasm-bindgen` 与 TypeScript 交互。

## [Additional Markdown]

### assets/project-template.md

# Dioxus 项目模板

## 项目结构

```
my-dioxus-app/
├── Cargo.toml
├── index.html
├── src/
│   ├── main.rs
│   ├── App.rsx
│   ├── routes/
│   │   ├── mod.rs
│   │   ├── home.rsx
│   │   └── about.rsx
│   ├── components/
│   │   ├── mod.rs
│   │   └── counter.rsx
│   └── server_fn/
│       ├── mod.rs
│       └── api.rs
├── public/
│   └── styles.css
└── static/
    └── data.json
```

## Cargo.toml

```toml
[package]
name = "my-dioxus-app"
version = "0.1.0"
edition = "2021"

[dependencies]
dioxus = { version = "0.7", features = ["fullstack"] }
serde = { version = "1.0", features = ["derive"] }

[dev-dependencies]
dioxus-hot-reload = "0.5"
```

## main.rs

```rust
use dioxus::prelude::*;

fn main() {
    launch(App);
}
```

## App.rsx

```rust
use dioxus::prelude::*;
use crate::routes::{Home, About};

#[component]
fn App() -> Element {
    rsx! {
        div {
            class: "app",
            h1 { "My Dioxus App" }
            nav {
                a { href: "/" } { "Home" }
                a { href: "/about" } { "About" }
            }
            main {
                Home {}
                About {}
            }
            footer {
                p { "© 2024 My Dioxus App" }
            }
        }
    }
}
```

## routes/home.rsx

```rust
use dioxus::prelude::*;

#[component]
pub fn Home() -> Element {
    rsx! {
        div {
            h2 { "Welcome to Dioxus!" }
            p { "This is the home page." }
            button {
                onclick: |_| println!("Button clicked!")
            } { "Click me" }
        }
    }
}
```

## routes/about.rsx

```rust
use dioxus::prelude::*;

#[component]
pub fn About() -> Element {
    rsx! {
        div {
            h2 { "About" }
            p { "This is a Dioxus application." }
        }
    }
}
```

## components/counter.rsx

```rust
use dioxus::prelude::*;
use dioxus::hooks::*;

#[component]
pub fn Counter() -> Element {
    let mut count = use_signal(cx, || 0);

    rsx! {
        div {
            class: "counter",
            button {
                onclick: move |_| count += 1;
            } { "Increment" }
            p { "Count: {count}" }
            button {
                onclick: move |_| count -= 1;
            } { "Decrement" }
        }
    }
}
```

## server_fn/api.rs

```rust
use dioxus::prelude::*;

#[server_fn("/api/hello")]
pub async fn hello(name: String) -> String {
    format!("Hello, {}!", name)
}

#[server_fn("/api/data")]
pub async fn fetch_data() -> Json<Vec<String>> {
    Json(vec!["Item 1", "Item 2", "Item 3"])
}
```

## public/styles.css

```css
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: Arial, sans-serif;
    line-height: 1.6;
}

.app {
    max-width: 1200px;
    margin: 0 auto;
    padding: 2rem;
}

nav {
    background: #f5f5f5;
    padding: 1rem;
    margin-bottom: 2rem;
}

nav a {
    color: white;
    text-decoration: none;
    margin-right: 1rem;
}

main {
    min-height: calc(100vh - 150px);
}

footer {
    background: #f5f5f5;
    padding: 1rem;
    text-align: center;
    color: white;
}

.counter {
    display: flex;
    gap: 1rem;
    align-items: center;
    padding: 2rem;
}

button {
    padding: 0.5rem 1rem;
    background: #007bff;
    color: white;
    border: none;
    border-radius: 4px;
    cursor: pointer;
}

button:hover {
    background: #0056b3;
}
```

## index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>My Dioxus App</title>
    <link rel="stylesheet" href="/styles.css">
</head>
<body>
    <div id="app"></div>
    <script type="module">
        import init from '/src/main.js'
        init('/app')
    </script>
</body>
</html>
```

## 运行项目

### 开发模式

```bash
cargo install dioxus-cli
dioxus serve --hot-reload
```

### 构建生产版本

```bash
cargo build --release
```

### 运行生产版本

```bash
dioxus serve --serve-static
```

### assets/quick-start.md

# Dioxus 快速入门

## 第一步：安装 Dioxus

```bash
# 使用 Cargo 安装
cargo install dioxus-cli

# 或者使用 bun/pnpm
bun install -g dioxus-cli
```

## 第二步：创建新项目

```bash
dioxus init my-dioxus-app
cd my-dioxus-app
```

## 第三步：启动开发服务器

```bash
dioxus serve --hot-reload
```

浏览器打开 http://localhost:8080

## 第四步：修改主组件

打开 `src/App.rsx`，修改为：

```rust
use dioxus::prelude::*;

#[component]
fn App() -> Element {
    rsx! {
        div {
            h1 { "Hello, Dioxus!" }
            p { "Welcome to your first Dioxus app." }
        }
    }
}
```

## 第五步：添加状态

修改 `src/App.rsx`：

```rust
use dioxus::prelude::*;
use dioxus::hooks::*;

#[component]
fn App() -> Element {
    let mut count = use_signal(cx, || 0);

    rsx! {
        div {
            h1 { "Hello, Dioxus!" }
            p { "Count: {count}" }
            button {
                onclick: move |_| count += 1;
            } { "Increment" }
        }
    }
}
```

## 第六步：添加路由

1. 安装路由依赖：

```bash
cargo add dioxus-router
```

2. 修改 `src/main.rs`：

```rust
use dioxus::prelude::*;
use dioxus::router::{Route, Router, Link};

fn main() {
    launch(App);
}

#[component]
fn App() -> Element {
    rsx! {
        Router {
            Route { to: "/", Home {} }
            Route { to: "/about", About {} }
        }
    }
}
}
```

## 第七步：添加样式

创建 `public/styles.css`：

```css
body {
    font-family: Arial, sans-serif;
    padding: 2rem;
    max-width: 1200px;
    margin: 0 auto;
}

h1 {
    color: #333;
    border-bottom: 2px solid #007bff;
    padding-bottom: 0.5rem;
}
```

在 `src/App.rsx` 中引入：

```rust
use dioxus::prelude::*;

#[component]
fn App() -> Element {
    rsx! {
        link {
            rel: "stylesheet",
            href: "/styles.css"
        }
        // ... 组件代码
    }
}
```

## 第八步：构建和部署

```bash
# 开发构建
cargo build

# 生产构建
cargo build --release

# 使用 Dioxus 部署
cargo install dioxus-cli
dioxus build
dioxus serve
```

## 下一步

- [添加路由](https://dioxuslabs.com/learn/0.7/essentials/router/)
- [添加状态](https://dioxuslabs.com/learn/0.7/essentials/basics/)
- [添加后端](https://dioxuslabs.com/learn/0.7/tutorial/backend)
- [数据库集成](https://dioxuslabs.com/learn/0.7/tutorial/databases)
- [打包应用](https://dioxuslabs.com/learn/0.7/tutorial/bundle)

### references/core-concepts.md

# Dioxus 核心概念和模式

## 组件模型

### Props（属性）
组件接受的参数，需要 derive 以下 traits：
- `Props` - Dioxus 特性
- `PartialEqual` - 允许部分更新
- `Clone` - 允许克隆
- `Memoized` - 默认启用

```rust
#[derive(Props, PartialEq, Clone)]
struct MyComponentProps {
    title: String,
    count: i32,
}
```

### Element（元素）
组件的返回类型，代表要渲染的 UI 树。

### 宏宏
- `#[component]` - 标记组件函数
- `#[server_fn]` - 标记服务端函数
- `rsx! {}` - 定义 UI 结构
- `use_signal()` - 创建响应式状态
- `use_coroutine()` - 运行异步操作
- `use_context()` - 访问全局上下文

## Hooks

### 响应式状态

#### use_signal
创建本地状态信号。

```rust
let mut count = use_signal(cx, || 0);
```

#### use_context
访问全局上下文。

```rust
let theme = use_context(cx, || "light".to_string());
```

#### use_coroutine
运行异步代码并更新状态。

```rust
use_coroutine(cx, |cx| async move {
    // 异步操作
    result.set(await fetch_data().await);
});
```

### 高级 Hooks

#### use_memo
Memoize 昂贵的计算。

```rust
let result = use_memo(cx, move || {
    expensive_calculation(*count)
}, (*count));
```

#### use_resource
管理异步资源，自动重试和缓存。

```rust
let data = use_resource(cx, |cx| async move {
    fetch_data().await
});
```

## 渲染

### 条件渲染
使用 `if` 进行条件渲染。

```rust
rsx! {
    if *loading.get() {
        p { "Loading..." }
    } else {
        p { "Content loaded" }
    }
}
```

### 列表渲染
使用迭代器渲染列表。

```rust
let items = vec!["Item 1", "Item 2"];

rsx! {
    ul {
        items.iter().map(|item| rsx! {
            li { key: item } { item }
        })
    }
}
```

### 表达式片段
使用闭包返回元素。

```rust
rsx! {
    div {
        (0..5).map(|i| rsx! {
            span { "Item {i}" }
        })
    }
}
```

## 事件处理

### 点击事件

```rust
button {
    onclick: move |_| {
        count += 1;
    }
} { "Increment" }
```

### 表单事件

```rust
input {
    r#type: "text",
    value: "{name}",
    oninput: move |e| name.set(e.value()),
}
```

### 键盘事件

```rust
input {
    onkeydown: move |e| {
        if e.key() == "Enter" {
            submit.call(());
        }
    }
}
```

## 路由

### 路由定义

```rust
use dioxus::router::{Route, Router};

rsx! {
    Router {
        Route { to: "/", Home {} }
        Route { to: "/about", About {} }
    }
}
```

### 导航链接

```rust
use dioxus::router::NavLink;

rsx! {
    NavLink {
        to: "/about"
    } { "About" }
}
```

### 程序导航

```rust
use dioxus::router::use_navigator;

let nav = use_navigator(cx);

// 在事件中
nav.push("/profile");
nav.back();
nav.replace("/login");
```

## 表单

### 受控组件

```rust
input {
    r#type: "text",
    value: "{value}",
}
```

### 表单提交

```rust
form {
    onsubmit: move |e| {
        e.prevent_default();
        handle_submit(e);
    }
}
```

### 表单验证

使用 `Pattern` 或手动验证：

```rust
#[derive(Props, Clone)]
struct FormProps {
    on_submit: Callback<Formdata>,
}

#[component]
fn Form(props: FormProps) -> Element {
    rsx! {
        form {
            onsubmit: move |e| {
                if is_valid(e) {
                    props.on_submit.call(e.data());
                }
            }
        }
    }
}
```

## 服务器端渲染

### 基本 SSR

```rust
#[server_fn("/")]
async fn serve_home() -> String {
    render_to_string(|cx| rsx! { App {} })
}
```

### 静态站点生成（SSG）

```rust
#[server_fn("/static/")]
async fn serve_static() -> Response {
    static_files(&PathBuf::from("static")).serve(cx)
}
```

### 增量静态生成（ISR）

```rust
#[server_fn("/")]
async fn serve_incremental() -> String {
    let html = render_to_string(|cx| rsx! { App {} });

    Response::Ok()
        .content_type("text/html")
        .body(html)
}
```

## 数据获取

### 服务端函数

```rust
#[server_fn("/api/data")]
async fn get_data() -> Json<DataType> {
    let data = fetch_from_database().await;
    Json(data)
}
```

### 资源钩子

```rust
#[server_fn(Resource::new(resource_path()))]
async fn get_resource(id: Uuid) -> Response<String> {
    let data = resource.data.await;
    Html(render! {
        div { "{data}" }
    })
}
```

## 性能优化

### Memoization

Dioxus 默认 memoize 所有组件。对于昂贵的计算：

```rust
let result = use_memo(cx, move || {
    expensive_calculation(*count)
}, (*count));
```

### 避免不必要的克隆

使用引用传递：

```rust
// 不好
button {
    onclick: move |_| {
        process(data.clone());
    }
}

// 好
button {
    onclick: move |_| {
        process(&data);
    }
}
```

### 虚拟列表

对于长列表，使用虚拟滚动：

```rust
use dioxus::fullstack::virtual_scroller::*;

rsx! {
    VirtualScroller {
        items: large_list,
        row_height: 50.0,
        each: |item| rsx! {
            div { "{item}" }
        }
    }
}
```

## 最佳实践

### 组件设计

1. **单一职责**：每个组件只做一件事
2. **可重用**：通过 props 和组合实现复用
3. **纯函数**：尽可能保持组件纯函数
4. **类型安全**：充分利用 Rust 的类型系统

### 状态管理

1. **最小化状态**：只存储必要的状态
2. **提升状态**：共享状态提升到最近的共同祖先
3. **使用上下文**：全局状态使用 Context API
4. **避免 prop drilling**：使用 Context 而不是层层传递

### 错误处理

1. **错误边界**：捕获子组件错误
2. **优雅降级**：提供友好的错误消息
3. **重试机制**：对可重试的操作实现重试
4. **加载状态**：明确处理加载、成功和错误状态

### 测试

1. **单元测试**：测试组件逻辑
2. **集成测试**：测试组件交互
3. **E2E 测试**：测试端到端功能
4. **性能测试**：测量渲染性能

## 常见问题

### Q: 为什么组件不更新？

A: 检查以下几点：
- Props 是否实现 `PartialEqual`？
- 是否调用了 `needs_update()`？
- 信号是否正确设置？

### Q: 如何处理加载状态？

A: 使用枚举和信号：

```rust
#[derive(Clone, Copy)]
enum State {
    Loading,
    Loaded(Data),
    Error(String),
}

let state = use_signal(cx, || State::Loading);

rsx! {
    match &*state.get() {
        State::Loading => rsx! { p { "Loading..." } },
        State::Loaded(data) => rsx! { p { "{data}" } },
        State::Error(msg) => rsx! { p { "Error: {msg}" } },
    }
}
```

### Q: 如何优化大型列表渲染？

A: 使用虚拟滚动和 memoization：

```rust
rsx! {
    VirtualScroller {
        items: large_list,
        row_height: 50,
    }
}
```

### Q: 支持动画吗？

A: Dioxus 支持通过 CSS 动画和过渡：

```rust
rsx! {
    div {
        class: "fade-in",
        style: "transition: opacity 0.3s ease-in-out;"
    } {
        "Content"
    }
}
```

### Q: 如何处理表单验证？

A: 使用 Pattern 和验证状态：

```rust
#[derive(Props, Clone)]
struct FormProps {
    on_submit: Callback<Formdata>,
}

#[component]
fn Form(props: FormProps) -> Element {
    let valid = use_signal(cx, || true);
    let errors = use_signal(cx, || Vec::new());

    rsx! {
        form {
            onsubmit: move |e| {
                e.prevent_default();
                if *valid.get() {
                    props.on_submit.call(e.data());
                }
            }
        }
    }
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "space-water-bear",
  "slug": "dioxus-framework",
  "displayName": "Dioxus Framework",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771839658830,
    "commit": "https://github.com/openclaw/skills/commit/640bb9218b3d9d5cade081be8c5c13f2289bb6d8"
  },
  "history": []
}
```

