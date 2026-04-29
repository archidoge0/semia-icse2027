---
name: gowok
description: "Gowok: Golang Premwok. The Golang library that helps you to build your own project starter (or framework, possibly)."
metadata:
  author: hadihammurabi
  version: "2026.2.5"
---

Gowok is a library that contains a lot of functions that help you to build [Go](https://go.dev) project.

It has some utilities like:
* config loader,
* project bootstrapper,
* HTTP response builder,
* nil safety,
* password hash, and so on.

The Background

Even using framework, build a Golang project still tiring.
So many repetitive tasks have to done by developer.
The worst, that activities almost same, like:
* managing database connection(s),
* bootstrapping HTTP (or anything) server,
* make utility functions, and so on.

Gowok here to end this nightmare.
Don't worry about your work anymore.

The Use Cases

* **REST API Backend Service**

    Gowok ships with built-in support for HTTP server through
    the net/http which you can used to build REST API.

* **Microservice with GRPC**

    Gowok also provide microservices communication via GRPC,
    it possible to works with HTTP in parallel.

* **Event Driven Listener (Worker)**

    Gowok has runner and hooks management that can used to setup event listener.
    Every listeners will registered in bootstrapping process.

The Developer Experience

Gowok aims to be easy to use that can increase developer's productivity.
All features are designed to follow official and community coding pattern.
Plus, the libraries used are as familiar as possible to many developers.
Everything understandable here.


For example, if you ask how to run project using Gowok.
The answer would be easy.

Yappp..!! Just load the project then call `Run()` function.

Example:
```go
gowok.Run()
```

That easy, broh!

The Development Status

In this time, Gowok still [version 0.x.x](https://github.com/gowok/gowok/releases).
With ongoing development, it will be more stable and ready to use widely.

Although, our team uses Gowok as everyday tool in peaceful work.

## Core

| Topic | Description | Reference |
|-------|-------------|-----------|
| Getting Started | starting new project | [getting-started](references/getting-started.md) |
| Configuration | configuration structure, reading config values starting new project| [configuration](references/configuration.md) |
| Runner | manage how to run the project | [runner](references/runner.md) |
| Singleton | object container, global long-lived object management | [singleton](references/singleton.md) |
| Web | HTTP server, router | [web](references/web.md) |

## Features

| Topic | Description | Reference |
|-------|-------------|-----------|
| Some (Nil Safety) | wrapping nilable value for safety access | [some](references/some.md) |
| SQL | connect to multiple SQL servers with different connection types | [sql](references/sql.md) |


## [Additional Markdown]

### references/configuration.md

---
name: configuration
description: configuration structure, reading config values starting new project
---

# Configuration
Gowok configured by `config.yaml` file.
This file is auto-loaded while the project runs.
It designed to be as intuitive as possible.

In this page, you will see the configuration structure and 
how to read all values.

## Structure

* `web`
    * `enabled` (bool, default: false) - It will make HTTP server start or not.
    * `host` (string) - Address that will be used for HTTP server listener. Example: `localhost:8080`, `:8080`.
    * `log`
        * `enabled` (bool, default: false) - It will make HTTP log show or not.
    * `cors`
        * `enabled` (bool, default: false) - It will make CORS middleware enabled or not.
        * `allow_origins` (string) - List of allowed origins. Format: address1,address2,address3. Example: `example.com,sub.example.com`.
        * `allow_methods` (string) - List of allowed methods. Format: method1,method2,method3. Example: `GET,POST,PUT,DELETE`.
        * `allow_headers` (string) - List of allowed headers. Format: headerKey1,headerKey2. Example: `Authorization,X-API-Key`.
    * `pprof`
        * `enabled` (bool, default: false) - It will make PProf interface accessible or not.
        * `prefix` (string) - Path that Pprof interface can accessed. Example: `/system/`.
* `grpc`
    * `enabled` (bool, default: false) - It will make GRPC start or not.
    * `host` (string) - Address that will be used for GRPC server listener. Example: `localhost:50051`,`:50051`.

* `net`
    * `enabled` (bool, default: false) - It will make GRPC start or not.
    * `type` (string) - Type of net listener, you can choose one of `tcp` or `unix`.
    * `address` (string) - Address that will be used for net listener. Example: `localhost:5431`,`:5431`,`/tmp/my.sock`.
* `security`
    * `secret` (string) - Random secret used for encrypt or hash actions, like JWT creation, password hash salt, etc.
* `sql`
    * $name (string) - Any text will used for connection name.
        * `enabled` (bool, default: false) - It will make this SQL connection active or not.
        * `driver` (string) - Define driver that used to interact to SQL server.
        * `dsn` (string) - Connection string that used to connect to SQL server. This format depends on driver used.
* `others`
    * $key (string) : $value (string)

## Reading
To read configuration values, you can use this:
```go
fmt.Println(
    gowok.Config,
)
```
This shows object of configuration that serialized into `gowok.Config` struct.

If you want something raw, use this:
```go
fmt.Println(
    gowok.Config.Map(),
)
```
This shows configuration as `map[string]any`,
flexible way that allow you to make custom configuration.

### references/getting-started.md

---
name: getting-started
description: starting new project
---

# Getting Started 🏁

## Installation
Run this command inside your project.
```bash
go get github.com/gowok/gowok
```

## Import in Project
In your `main.go`, write code like following example:
```go
package main

import "github.com/gowok/gowok"

func main() {
	gowok.Run()
}
```

## Create Configuration
1. Create a YAML file named `config.yaml`.
2. Then write this.
```yaml
web:
  enabled: true
  host: :8080
```

## Running the Project
Run this command inside your project.
```bash
go run main.go --config config.yaml
```

It will show output like this:
```
2025/01/13 10:43:09 INFO starting web
```

Your project now ready to use 🔥

Let's try to send a request using `curl`!

```bash
curl localhost:8080
```

It will show output like this:
```
404 page not found
```

It means that your project already run.
It can receive actual request and give response to it.


### references/runner.md

---
name: runner
description: manage how to run the project
---

# Runner

After Gowok read configuration, runner created in setting up process.
Runner will be used to manage how to run the project.

Let's see this example:
```go
gowok.Run()
```
`Run()` function will start the runner
and everything will running immediately.

### references/singleton.md

---
name: singleton
description: object container, global long-lived object management
---

# Singleton
An object container that holds single data type value.
It use get or create mechanism.
For that you need to pass creation function to the singleton constructor.

You can read the singleton value anytime.
If the value exists, it will be returned.
But, if not, creation function will be called.

## New
Create new singleton is easy.
You should import the package.
Then you can start doing that.

When you create new singleton, the creation function not called yet.
It will be called when you doing get for first time.
In other words, you can call it lazy-loaded.

```go
import "github.com/gowok/gowok/singleton"

var YourVar = singleton.New(func() YourType {
    return YourData
})
```

Example:
```go
var client = singleton.New(func() http.Client {
	return http.Client{}
})
```

## Getter/Setter
Retrieving value that holded by singleton is easy.
Just call the variable.

> Btw, you aren't call the variable, but you call function inside the variable.

```go
YourVar(...YourType)
```

This way will give you the value.

Also, you can pass new value as parameter.
If you do this, singleton will replace old value with the new one.

> Keep in mind, this is getter and setter in single gate.

Example:
```go
res, err := client().Get("api.example.com")
if err != nil {
    panic(err)
}
...
```

### references/some.md

---
name: some
description: wrapping nilable value for safety access
---

# Some (Nil Safety)
Have you ever seen this panic?
Something happens when you access data from nil pointer.

```
panic: runtime error: invalid memory address or nil pointer dereference
```

Package `some` will help you to prevent this problem by wrapping
nilable value and way to access it.

## Some
A struct that contains the value and state of existence.
If there is value, state will be true.

### Get
Value getter that returns the value and existence state.
If you call this, you need to store two variables.
```go
func Get() (YourType, bool)
```

Example:
```go
product, ok := some.Some[Product]{}.Get()
if !ok {
    fmt.Println("product is not found")
    return
}
...
```

### IsPresent
Check existence of value, returns `true` if value exists.
```go
func IsPresent() bool
```

Example:
```go
ok := some.Some[Product]{}.IsPresent()
if !ok {
    fmt.Println("product is not found")
    return
}
...
```

### OrElse
Get value with default value if not exists.
```go
func OrElse(defaultValue) YourType
```

Example:
```go
defaultValue := Product{Name: "terang bulan"}
product := some.Some[Product]{}.OrElse(defaultValue)
...
```

### OrElseFunc
Get value but if not exists, it will run function to get default value.
```go
func OrElseFunc(func() YourType) YourType
```

Example:
```go
product := some.Some[Product]{}.OrElseFunc(func() Product {
    return Product{Name: "terang bulan"}
})
...
```

### OrPanic
Get value but if not exists, it will panic.
You can put an error as parameter, it will be used as message.

```go
func OrPanic(...error) YourType
```

Example:
```go
product := some.Some[Product]{}.OrPanic()
...
```

### IfPresent
Receive a callback function that will be called when the value is present.

```go
func IfPresent(func(value YourType))
```

Example:
```go
some.Some[Product]{}.IfPresent(func(product Product) {
    ...
})
```

## Helpers
Functions that help you to use `some` easily.

### Empty
Create empty data with defined type.
```go
some.Empty[YourType]()
```

Example:
```go
product := some.Empty[Product]()
```

### Of
Wrap data as nil safely.
No need to define the data type here, because it will be automatically
recognized by data given.

```go
some.Of(yourData)
```

Example:
```go
product := some.Of(Product{})
```

### references/sql.md

---
name: sql
description: connect to multiple SQL servers with different connection types
---

# SQL
Database management system that officially supported by Go's standard library.
To use this in Gowok, you need to do configuration (read [ this page ](/guide/configuration.html#structure)).

In Gowok, you can connect to multiple SQL servers with different connection types.
Every connection will identified by name.
Connection name can be anything, as long as it easy to remember.

Example scenario with multiple SQL connections:
* name: master, driver: mariadb
* name: transaction, driver: postgres

## Driver Setup
After configure SQL inside configuration file, you need to install the driver.
It's easy, just import it.


```go
// choose one or some as you want
import _ "github.com/go-sql-driver/mysql"
import _ "github.com/lib/pq"
import _ "github.com/mattn/go-sqlite3"
```

Then run this command:
```bash
go mod tidy
```
Now, you ready to use SQL in your project.

## Get Connection
SQL operations done by the connection.
To get it, you can do this way:
```go
import "github.com/gowok/gowok"

gowok.SQL.Conn()


// or with name
gowok.SQL.Conn("master")
gowok.SQL.Conn("transactions")
```

* If you get connection without define the name or
you get unknown connection, Gowok will give you connection named `default`.
* If it doesn't exist, Gowok will give you `some.Some[sql.DB]{}` (empty nil safety).

Since getting SQL connection gives you `some.Some`, you need to unwrap value by [ nil safety way ](/guide/some.html#some).

Example:
```go
var result int
err := gowok.SQL.Conn("master").OrPanic().QueryRow("SELECT 1").Scan(&result)
if err != nil {
    fmt.Println(err)
    return
}
fmt.Println(result)
```

You agree if it is easy, right? 😎

### references/web.md

---
name: web
description: HTTP server, router
---

# Web
Interface to do web server activities, most of all are routing.
This page will cover how to routing with all possible use cases.

## Preparations
1. You need to create a function that follow `gowok.ConfigureFunc`.
```go
func ConfigureRoute() {
    // TODO: routes goes here
}
```

2. Register this func into `project.Configures`.
```go
func main() {
    gowok.
        Configures(ConfigureRoute).
        Run()
}
```

## Basic
All route can registered by this way.
```go
gowok.Web.HandleFunc(method, path, http.HandlerFunc)
```

Example:
```go
gowok.Web.HandleFunc("GET", "/", func(w http.ResponseWriter, r *http.Request) {
    // TODO: your logics goes here
})
```

## Helpers
For most HTTP request methods (GET, POST, PUT, and so on),
supported by router helpers.
By doing this way, your code will shorter and straight forward.
Most important, this will look like something familiar.

### Get
```go
gowok.Web.Get(path, http.HandlerFunc)
```

### Post
```go
gowok.Web.Post(path, http.HandlerFunc)
```

### Put
```go
gowok.Web.Put(path, http.HandlerFunc)
```

### Patch
```go
gowok.Web.Patch(path, http.HandlerFunc)
```

### Delete
```go
gowok.Web.Delete(path, http.HandlerFunc)
```

## Group
If you have any group of route, this feature will useful.
A route group is collection of routes with same prefix.
So, you no need to write same thing any more.

To create a group you can do this.
```go
groupName := gowok.Web.Group(prefix)
```

Example:
```go
products := gowok.Web.Group("/products")
products.Get("", func(w http.ResponseWriter, r *http.Request) {})
products.Post("", func(w http.ResponseWriter, r *http.Request) {})
products.Put("", func(w http.ResponseWriter, r *http.Request) {})
products.Patch("", func(w http.ResponseWriter, r *http.Request) {})
products.Delete("", func(w http.ResponseWriter, r *http.Request) {})
```
Now, you have routes of products CRUD.

Easy, right?

Your career brighter right now 😎

## Conclusion
```go
package main

import "github.com/gowok/gowok"

func main() {
    gowok.
        Configures(ConfigureRoute).
        Run()
}

func ConfigureRoute() {
    gowok.Web.HandleFunc("GET", "/", func(w http.ResponseWriter, r *http.Request) {})

    products := gowok.Web.Group("/products")
    products.Get("", func(w http.ResponseWriter, r *http.Request) {})
    products.Post("", func(w http.ResponseWriter, r *http.Request) {})
    products.Put("", func(w http.ResponseWriter, r *http.Request) {})
    products.Patch("", func(w http.ResponseWriter, r *http.Request) {})
    products.Delete("", func(w http.ResponseWriter, r *http.Request) {})
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hadihammurabi",
  "slug": "gowok",
  "displayName": "Gowok",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1770260084106,
    "commit": "https://github.com/openclaw/skills/commit/c0e3d33771891102c5bf3b5a048e24e5af269ce9"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1770260170534,
      "commit": "https://github.com/clawdbot/skills/commit/ad0db236578bdad19b4f048876b80355a884ac92"
    }
  ]
}
```

