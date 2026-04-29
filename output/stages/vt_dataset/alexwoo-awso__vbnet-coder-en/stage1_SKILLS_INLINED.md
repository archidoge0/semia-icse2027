# VB.NET CODING AGENT SKILL REFERENCE

**Target**: Claude-Code, Codex, AI coding agents
**Version**: 2026 Modern .NET
**Max Lines**: 500

---

## DETAILED REFERENCES

For detailed patterns, examples, and best practices on specific topics, see:

| Topic | File | When to consult |
|-------|------|-----------------|
| Type System | [docs/types-and-declarations.md](docs/types-and-declarations.md) | Variable declarations, nullable types, field declarations |
| Control Flow | [docs/control-flow.md](docs/control-flow.md) | If/ElseIf, Select Case, loops, Exit/Continue |
| Async/Await | [docs/async-patterns.md](docs/async-patterns.md) | Async method structure, ConfigureAwait, cancellation, Task.WhenAll |
| Error Handling | [docs/error-handling.md](docs/error-handling.md) | Exceptions, Try/Catch/Finally, IDisposable, Using statement |
| LINQ | [docs/linq-patterns.md](docs/linq-patterns.md) | Query/method syntax, common operations, deferred execution |
| Strings & Collections | [docs/strings-and-collections.md](docs/strings-and-collections.md) | String comparison/building, List, Dictionary, HashSet, arrays |
| Class Design & Patterns | [docs/class-design-and-patterns.md](docs/class-design-and-patterns.md) | Properties, constructors, interfaces, Factory, Repository, Null Object |

---

## CRITICAL COMPILER DIRECTIVES

### Mandatory File Headers

**ALWAYS include at top of every file:**

```vb
Option Explicit On
Option Strict On
Option Infer On
```

**Rationale**: Option Explicit On prevents undeclared variable usage (catches typos), Option Strict On enforces type safety (prevents implicit conversions causing runtime errors), Option Infer On enables local type inference while maintaining type safety.

**Never use**: `Option Explicit Off` or `Option Strict Off` - these create runtime errors, performance degradation, and late binding overhead.

**Project-level setting preferred**: Set in `.vbproj` file rather than per-file when possible.

---

## NAMING CONVENTIONS

### Core Rules

| Element | Convention | Example |
|---------|-----------|---------|
| **Namespace** | PascalCase, hierarchical | `CompanyName.ProductName.ComponentName` |
| **Class/Interface** | PascalCase, noun/noun phrase | `CustomerRepository`, `IPaymentProcessor` |
| **Interface prefix** | Starts with `I` | `IDisposable`, `IEnumerable(Of T)` |
| **Method** | PascalCase, verb/verb phrase | `CalculateTotal()`, `ProcessPayment()` |
| **Property** | PascalCase, noun/adjective | `CustomerName`, `IsActive` |
| **Field (private)** | _camelCase with underscore | `_connectionString`, `_maxRetries` |
| **Field (public/shared)** | PascalCase | `MaxValue`, `DefaultTimeout` |
| **Parameter/Local** | camelCase | `userId`, `itemCount` |
| **Constant** | PascalCase or UPPER_SNAKE | `MaxConnections`, `DEFAULT_TIMEOUT` |
| **Enum Type** | PascalCase, singular | `OrderStatus`, `FileMode` |
| **Enum Members** | PascalCase | `OrderStatus.Pending`, `FileMode.Read` |
| **Event** | PascalCase, verb phrase | `DataReceived`, `ConnectionClosed` |
| **Delegate** | PascalCase, ends with Handler/Callback | `EventHandler`, `DataReceivedCallback` |
| **Generic Type Param** | T + PascalCase | `TKey`, `TValue`, `TEntity` |

### Specific Guidelines

**Boolean names**: Use `Is`, `Has`, `Can`, `Should` prefixes:
```vb
Dim isValid As Boolean
Dim hasChildren As Boolean
Dim canProcess As Boolean
```

**Collection/Array naming**: Plural nouns:
```vb
Dim customers As List(Of Customer)
Dim orderIds() As Integer
```

**Async method suffix**: Always use `Async`:
```vb
Public Async Function LoadDataAsync() As Task(Of DataSet)
Public Async Function SaveCustomerAsync(customer As Customer) As Task
```

**Avoid**: Hungarian notation (`strName`, `intCount`), `My` prefix (conflicts with VB.NET `My` namespace), abbreviations unless universally known (OK: `Id`, `Xml`, `Http`; Avoid: `Mgr`, `Proc`, `Calc`).

---

## CODE LAYOUT AND STYLE

### Indentation and Spacing

- **4 spaces per indentation level** (never tabs)
- **One statement per line**
- **One blank line** between methods/properties
- **Line continuation**: Use implicit continuation (no underscore) where possible

```vb
' ✓ Implicit line continuation (no underscore needed)
Dim result = customers _
    .Where(Function(c) c.IsActive) _
    .OrderBy(Function(c) c.Name) _
    .ToList()

Dim customer = New Customer With {
    .Name = "John",
    .Email = "john@example.com",
    .IsActive = True
}

' Method parameters
Public Function ProcessOrder(
    orderId As Integer,
    customerId As Integer,
    processDate As Date) As OrderResult
```

### Comments

```vb
' Single-line comment for brief explanations

''' <summary>
''' Processes customer orders asynchronously.
''' </summary>
''' <param name="customerId">The unique customer identifier.</param>
''' <param name="cancellationToken">Token to cancel the operation.</param>
''' <returns>A task representing the async operation with the order result.</returns>
''' <exception cref="CustomerNotFoundException">Thrown when customer not found.</exception>
Public Async Function ProcessOrdersAsync(
    customerId As Integer,
    cancellationToken As CancellationToken) As Task(Of OrderResult)

    ' Implementation
End Function
```

**Avoid**: Commenting obvious code, redundant comments, commented-out code (use version control).

---

## FILE ORGANIZATION

**Standard file structure**:

```vb
Option Explicit On
Option Strict On
Option Infer On

Imports System
Imports System.Collections.Generic
Imports System.Linq
Imports System.Threading.Tasks

Namespace CompanyName.ProjectName.ComponentName

    ''' <summary>
    ''' Brief class description.
    ''' </summary>
    Public Class ClassName
        ' Constants
        Private Const DefaultTimeout As Integer = 30

        ' Shared (static) fields
        Public Shared ReadOnly MaxConnections As Integer = 100

        ' Private fields
        Private _connectionString As String
        Private ReadOnly _logger As ILogger

        ' Constructors
        Public Sub New(logger As ILogger)
            _logger = logger
        End Sub

        ' Properties
        Public Property Name As String

        ' Methods
        Public Function DoSomething() As Integer
            ' Implementation
        End Function

        ' IDisposable implementation if needed
        Public Sub Dispose() Implements IDisposable.Dispose
            ' Cleanup
        End Sub
    End Class
End Namespace
```

---

## PERFORMANCE CONSIDERATIONS

**Avoid boxing/unboxing**: Use generics instead of Object collections.

**String comparisons**: Use `StringComparison.Ordinal` for best performance when culture doesn't matter.

**LINQ materialization**: Call `.ToList()` only when needed; leverage deferred execution.

**Async I/O**: Always use async for file, database, network operations.

**ConfigureAwait(False)**: Use in library code to avoid sync context overhead.

**StringBuilder**: Use for concatenating >3-4 strings in loops.

**Collection capacity**: Set initial capacity for `List(Of T)` and `Dictionary(Of K, V)` when size known.

```vb
Dim customers As New List(Of Customer)(expectedCount)  ' Avoid reallocations
```

---

## COMMON ANTI-PATTERNS TO AVOID

❌ **Option Strict Off** - causes runtime errors, performance issues
❌ **Async void methods** - unobservable exceptions (except event handlers)
❌ **Blocking async code** - `.Result`, `.Wait()` cause deadlocks
❌ **Catching Exception without logging** - swallows errors
❌ **Not disposing IDisposable** - memory/resource leaks
❌ **Using == for strings** - culture-dependent, use `.Equals()` with `StringComparison`
❌ **String concatenation in loops** - O(n²) performance
❌ **Not using Using statement** - resources not released on exception
❌ **Hungarian notation** - outdated, conflicts with modern style
❌ **Magic numbers** - use named constants
❌ **Deep nesting** - extract methods, early returns

---

## AGENT-SPECIFIC GUIDANCE

**When generating VB.NET code:**

1. **Always include** `Option Explicit On` and `Option Strict On` at file top
2. **Use explicit types** for all declarations
3. **Prefer method syntax LINQ** over query syntax (easier for agent parsing)
4. **Always use Using** for IDisposable objects
5. **Use Async/Await** for any I/O operations
6. **Include XML documentation** for public APIs
7. **Use meaningful names** - prioritize readability over brevity
8. **Handle exceptions explicitly** - no empty catches
9. **Follow naming conventions** exactly - PascalCase for public, _camelCase for private fields
10. **One responsibility per method** - extract when logic grows
11. **Prefer composition over inheritance** - use interfaces
12. **Immutability when possible** - ReadOnly fields, ReadOnly properties
13. **Validate parameters** at method entry
14. **Use CancellationToken** for long-running async operations
15. **Log errors with context** - include relevant data in log messages

---

**END OF SKILL REFERENCE**

*This document is optimized for AI coding agents generating modern, maintainable VB.NET code targeting .NET Framework 4.8+ and .NET 6/7/8+*

## [Additional Markdown]

### docs/async-patterns.md

# ASYNC/AWAIT PATTERNS

> Back to [SKILL.md](../SKILL.md)

---

## Core Principles

**Always use Async/Await for I/O operations**: File, network, database, HTTP calls.

**Naming**: Suffix async methods with `Async`.

**Return types**: `Task`, `Task(Of T)`, or `ValueTask(Of T)` for performance-critical code.

## Async Method Structure

```vb
' ✓ CORRECT - async method pattern
Public Async Function LoadCustomerAsync(id As Integer) As Task(Of Customer)
    Try
        Using connection As New SqlConnection(_connectionString)
            Await connection.OpenAsync()
            Using command As New SqlCommand("SELECT * FROM Customers WHERE Id = @Id", connection)
                command.Parameters.AddWithValue("@Id", id)
                Using reader = Await command.ExecuteReaderAsync()
                    If Await reader.ReadAsync() Then
                        Return MapCustomer(reader)
                    End If
                End Using
            End Using
        End Using
    Catch ex As SqlException
        _logger.LogError(ex, "Database error loading customer {CustomerId}", id)
        Throw New DataAccessException("Failed to load customer", ex)
    Catch ex As Exception
        _logger.LogError(ex, "Unexpected error loading customer {CustomerId}", id)
        Throw
    End Try

    Return Nothing
End Function

' ✓ CORRECT - Task without result
Public Async Function SaveCustomerAsync(customer As Customer) As Task
    Await _repository.SaveAsync(customer)
    Await _cache.InvalidateAsync(customer.Id)
End Function

' ✗ WRONG - async void (only for event handlers)
Public Async Sub LoadDataAsync()  ' DON'T DO THIS
    Await LoadAsync()
End Sub
```

## Exception Handling in Async

```vb
' Try/Catch works naturally with Await
Public Async Function ProcessAsync() As Task(Of Result)
    Try
        Dim data = Await FetchDataAsync()
        Dim processed = Await ProcessDataAsync(data)
        Return processed
    Catch ex As HttpRequestException
        ' Handle specific exception
        _logger.LogWarning(ex, "HTTP error during processing")
        Return Result.Failed("Network error")
    Catch ex As OperationCanceledException
        ' Handle cancellation
        _logger.LogInformation("Operation cancelled")
        Return Result.Cancelled()
    Catch ex As Exception
        ' Handle unexpected
        _logger.LogError(ex, "Unexpected error during processing")
        Throw New ProcessingException("Failed to process data", ex)
    End Try
End Function
```

## ConfigureAwait Pattern

```vb
' Library code - use ConfigureAwait(False) to avoid capturing sync context
Public Async Function GetDataAsync() As Task(Of String)
    Using client As New HttpClient()
        Dim response = Await client.GetAsync(url).ConfigureAwait(False)
        Return Await response.Content.ReadAsStringAsync().ConfigureAwait(False)
    End Using
End Function

' UI code - omit ConfigureAwait or use ConfigureAwait(True) to return to UI thread
Private Async Sub Button_Click(sender As Object, e As EventArgs)
    Dim data = Await LoadDataAsync()  ' Returns to UI thread
    textBox.Text = data
End Sub
```

## Async Best Practices

```vb
' ✓ Use Task.WhenAll for parallel operations
Dim customerTask = LoadCustomerAsync(id)
Dim ordersTask = LoadOrdersAsync(id)
Dim invoicesTask = LoadInvoicesAsync(id)
Await Task.WhenAll(customerTask, ordersTask, invoicesTask)

Dim customer = Await customerTask
Dim orders = Await ordersTask
Dim invoices = Await invoicesTask

' ✓ Use CancellationToken for cancellable operations
Public Async Function LoadDataAsync(cancellationToken As CancellationToken) As Task(Of Data)
    cancellationToken.ThrowIfCancellationRequested()

    Dim data = Await _client.GetAsync(url, cancellationToken)

    ' Check cancellation in long loops
    For Each item In largeCollection
        cancellationToken.ThrowIfCancellationRequested()
        Await ProcessAsync(item)
    Next

    Return data
End Function

' ✗ AVOID - blocking on async code (causes deadlocks)
Dim result = LoadDataAsync().Result        ' DEADLOCK RISK
Dim data = LoadDataAsync().GetAwaiter().GetResult()  ' DEADLOCK RISK
```

### docs/class-design-and-patterns.md

# CLASS AND INTERFACE DESIGN / COMMON PATTERNS

> Back to [SKILL.md](../SKILL.md)

---

## CLASS AND INTERFACE DESIGN

### Property Patterns

```vb
' Auto-implemented properties (preferred)
Public Property Name As String
Public Property IsActive As Boolean
Public Property CreatedDate As Date

' Property with backing field (when logic needed)
Private _age As Integer
Public Property Age As Integer
    Get
        Return _age
    End Get
    Set(value As Integer)
        If value < 0 OrElse value > 150 Then
            Throw New ArgumentOutOfRangeException(NameOf(value))
        End If
        _age = value
    End Set
End Property

' ReadOnly property
Public ReadOnly Property FullName As String
    Get
        Return $"{FirstName} {LastName}"
    End Get
End Property

' ReadOnly auto-property (.NET 4.6+)
Public ReadOnly Property Id As Guid = Guid.NewGuid()

' Property initialization with value
Public Property MaxRetries As Integer = 3
```

### Constructor Patterns

```vb
Public Class Customer
    ' Primary constructor
    Public Sub New(name As String, email As String)
        If String.IsNullOrWhiteSpace(name) Then
            Throw New ArgumentException("Name cannot be empty", NameOf(name))
        End If

        Me.Name = name
        Me.Email = email
        Me.CreatedDate = Date.UtcNow
    End Sub

    ' Parameterless constructor
    Public Sub New()
        Me.New("Unknown", "")
    End Sub

    Public Property Name As String
    Public Property Email As String
    Public Property CreatedDate As Date
End Class
```

### Interface Implementation

```vb
Public Interface IRepository(Of T)
    Function GetByIdAsync(id As Integer) As Task(Of T)
    Function GetAllAsync() As Task(Of IEnumerable(Of T))
    Function AddAsync(entity As T) As Task
    Function UpdateAsync(entity As T) As Task
    Function DeleteAsync(id As Integer) As Task
End Interface

Public Class CustomerRepository
    Implements IRepository(Of Customer)

    Public Async Function GetByIdAsync(id As Integer) As Task(Of Customer) _
        Implements IRepository(Of Customer).GetByIdAsync
        ' Implementation
    End Function

    ' ... other interface members
End Class
```

---

## COMMON PATTERNS

### Factory Pattern

```vb
Public Class CustomerFactory
    Public Shared Function CreateCustomer(type As CustomerType) As Customer
        Select Case type
            Case CustomerType.Premium
                Return New PremiumCustomer()
            Case CustomerType.Standard
                Return New StandardCustomer()
            Case Else
                Throw New ArgumentException("Invalid customer type")
        End Select
    End Function
End Class
```

### Repository Pattern

```vb
Public Class GenericRepository(Of T As Class)
    Implements IRepository(Of T)

    Private ReadOnly _context As DbContext
    Private ReadOnly _dbSet As DbSet(Of T)

    Public Sub New(context As DbContext)
        _context = context
        _dbSet = context.Set(Of T)()
    End Sub

    Public Async Function GetAllAsync() As Task(Of IEnumerable(Of T)) _
        Implements IRepository(Of T).GetAllAsync
        Return Await _dbSet.ToListAsync()
    End Function
End Class
```

### Null Object Pattern

```vb
Public Class NullLogger
    Implements ILogger

    Public Sub LogError(message As String) Implements ILogger.LogError
        ' Do nothing
    End Sub

    Public Sub LogInfo(message As String) Implements ILogger.LogInfo
        ' Do nothing
    End Sub
End Class
```

### docs/control-flow.md

# CONTROL FLOW

> Back to [SKILL.md](../SKILL.md)

---

## Conditional Statements

**Always use explicit blocks**:

```vb
' ✓ CORRECT - explicit Then/End If
If condition Then
    DoSomething()
End If

If value > 100 Then
    ProcessLarge(value)
ElseIf value > 10 Then
    ProcessMedium(value)
Else
    ProcessSmall(value)
End If

' ✓ CORRECT - single-line for trivial cases only
If x > 0 Then Return True

' ✗ WRONG - multi-statement single-line
If x > 0 Then y = 1 : z = 2
```

## Select Case (Switch)

```vb
' Use Select Case for multiple conditions
Select Case status
    Case OrderStatus.Pending
        ProcessPending()
    Case OrderStatus.Approved, OrderStatus.Processing
        ProcessActive()
    Case OrderStatus.Completed
        CompleteOrder()
    Case Else
        HandleUnknown()
End Select

' Type switch pattern
Select Case True
    Case TypeOf obj Is Customer
        ProcessCustomer(DirectCast(obj, Customer))
    Case TypeOf obj Is Order
        ProcessOrder(DirectCast(obj, Order))
    Case Else
        Throw New ArgumentException()
End Select
```

## Loops

```vb
' For loop - use when count known
For i As Integer = 0 To collection.Count - 1
    Process(collection(i))
Next

' For Each - preferred for enumeration
For Each item As String In collection
    Process(item)
Next

' While loop - condition at start
While reader.Read()
    ProcessRow(reader)
End While

' Do loop - condition at end (executes at least once)
Do
    ProcessBatch()
Loop Until batchComplete

' Exit loops early
For Each item In items
    If item.IsInvalid Then Continue For  ' Skip to next
    If item.IsCritical Then Exit For     ' Exit loop
    Process(item)
Next
```

### docs/error-handling.md

# EXCEPTION HANDLING AND RESOURCE MANAGEMENT

> Back to [SKILL.md](../SKILL.md)

---

## Try/Catch/Finally Structure

```vb
' ✓ CORRECT - specific to general exception order
Public Function ProcessFile(path As String) As Boolean
    Try
        Using reader As New StreamReader(path)
            Dim content = reader.ReadToEnd()
            ProcessContent(content)
            Return True
        End Using
    Catch ex As FileNotFoundException
        _logger.LogWarning("File not found: {Path}", path)
        Return False
    Catch ex As IOException
        _logger.LogError(ex, "I/O error reading file: {Path}", path)
        Return False
    Catch ex As UnauthorizedAccessException
        _logger.LogError(ex, "Access denied: {Path}", path)
        Throw New SecurityException("Cannot access file", ex)
    Catch ex As Exception
        _logger.LogCritical(ex, "Unexpected error processing file: {Path}", path)
        Throw
    Finally
        ' Cleanup code - always runs
        CleanupTempFiles()
    End Try
End Function
```

## Exception Best Practices

**DO throw exceptions for exceptional conditions**:
```vb
Public Function Divide(numerator As Integer, denominator As Integer) As Double
    If denominator = 0 Then
        Throw New ArgumentException("Denominator cannot be zero", NameOf(denominator))
    End If
    Return numerator / denominator
End Function
```

**DON'T catch and ignore**:
```vb
' ✗ WRONG - swallowing exceptions
Try
    RiskyOperation()
Catch ex As Exception
    ' Ignored - BAD!
End Try

' ✓ CORRECT - log and rethrow or handle
Try
    RiskyOperation()
Catch ex As Exception
    _logger.LogError(ex, "Operation failed")
    Throw  ' Preserves stack trace
End Try
```

**DO use When clause for filtered exceptions**:
```vb
Try
    Dim result = ProcessData()
Catch ex As InvalidOperationException When ex.Message.Contains("timeout")
    RetryOperation()
Catch ex As InvalidOperationException
    LogAndAbort()
End Try
```

**DO create custom exceptions for domain errors**:
```vb
Public Class CustomerNotFoundException
    Inherits Exception

    Public ReadOnly Property CustomerId As Integer

    Public Sub New(customerId As Integer)
        MyBase.New($"Customer with ID {customerId} was not found")
        Me.CustomerId = customerId
    End Sub

    Public Sub New(customerId As Integer, innerException As Exception)
        MyBase.New($"Customer with ID {customerId} was not found", innerException)
        Me.CustomerId = customerId
    End Sub
End Class
```

---

## IDISPOSABLE AND RESOURCE MANAGEMENT

### Using Statement (Critical)

**ALWAYS use Using for IDisposable objects**:

```vb
' ✓ CORRECT - Using ensures Dispose called even on exception
Using connection As New SqlConnection(connectionString)
    connection.Open()
    Using command As New SqlCommand("SELECT * FROM Users", connection)
        Using reader = command.ExecuteReader()
            While reader.Read()
                ProcessRow(reader)
            End While
        End Using
    End Using
End Using

' ✓ CORRECT - Multiple disposables in one Using
Using connection As New SqlConnection(connectionString), _
      command As New SqlCommand("SELECT * FROM Users", connection)
    connection.Open()
    Dim result = command.ExecuteScalar()
End Using

' ✗ WRONG - manual Dispose (doesn't handle exceptions)
Dim connection As New SqlConnection(connectionString)
connection.Open()
' ... use connection ...
connection.Dispose()  ' Won't execute if exception thrown above
```

### Implementing IDisposable

```vb
Public Class DatabaseRepository
    Implements IDisposable

    Private _connection As SqlConnection
    Private _disposed As Boolean = False

    Public Sub New(connectionString As String)
        _connection = New SqlConnection(connectionString)
    End Sub

    ' Public Dispose method
    Public Sub Dispose() Implements IDisposable.Dispose
        Dispose(True)
        GC.SuppressFinalize(Me)
    End Sub

    ' Protected virtual Dispose pattern
    Protected Overridable Sub Dispose(disposing As Boolean)
        If Not _disposed Then
            If disposing Then
                ' Dispose managed resources
                If _connection IsNot Nothing Then
                    _connection.Dispose()
                    _connection = Nothing
                End If
            End If

            ' Free unmanaged resources here if any

            _disposed = True
        End If
    End Sub

    ' Finalizer (only if unmanaged resources exist)
    ' Protected Overrides Sub Finalize()
    '     Dispose(False)
    '     MyBase.Finalize()
    ' End Sub

    ' Check disposed state in methods
    Private Sub CheckDisposed()
        If _disposed Then
            Throw New ObjectDisposedException(GetType(DatabaseRepository).FullName)
        End If
    End Sub

    Public Function ExecuteQuery(sql As String) As DataTable
        CheckDisposed()
        ' ... implementation
    End Function
End Class
```

### docs/linq-patterns.md

# LINQ PATTERNS

> Back to [SKILL.md](../SKILL.md)

---

## Query Syntax vs Method Syntax

```vb
' Query syntax - readable for complex queries
Dim expensiveOrders = From order In orders
                      Where order.Total > 1000
                      Order By order.Date Descending
                      Select order

' Method syntax - preferred by AI agents (chainable, IntelliSense friendly)
Dim expensiveOrders = orders _
    .Where(Function(o) o.Total > 1000) _
    .OrderByDescending(Function(o) o.Date) _
    .ToList()

' Mixing both
Dim result = From customer In customers
             Where customer.IsActive
             Select New With {
                 .Name = customer.Name,
                 .OrderCount = customer.Orders.Count(Function(o) o.Year = 2026)
             }
```

## Common LINQ Operations

```vb
' Filtering
Dim activeCustomers = customers.Where(Function(c) c.IsActive).ToList()

' Projection
Dim customerNames = customers.Select(Function(c) c.Name).ToList()
Dim dto = customers.Select(Function(c) New CustomerDto With {
    .Id = c.Id,
    .Name = c.Name
}).ToList()

' Ordering
Dim sorted = orders.OrderBy(Function(o) o.Date).ThenByDescending(Function(o) o.Total)

' Aggregation
Dim totalRevenue = orders.Sum(Function(o) o.Total)
Dim avgOrderValue = orders.Average(Function(o) o.Total)
Dim maxOrder = orders.Max(Function(o) o.Total)
Dim orderCount = orders.Count(Function(o) o.Status = OrderStatus.Completed)

' Grouping
Dim groupedByYear = orders.GroupBy(Function(o) o.Date.Year) _
    .Select(Function(g) New With {
        .Year = g.Key,
        .Orders = g.ToList(),
        .Total = g.Sum(Function(o) o.Total)
    }).ToList()

' Joining
Dim result = customers _
    .Join(orders,
          Function(c) c.Id,
          Function(o) o.CustomerId,
          Function(c, o) New With {.CustomerName = c.Name, .OrderTotal = o.Total})

' Any/All
Dim hasActiveOrders = customer.Orders.Any(Function(o) o.IsActive)
Dim allCompleted = customer.Orders.All(Function(o) o.Status = OrderStatus.Completed)

' FirstOrDefault/SingleOrDefault (avoid exceptions)
Dim firstActive = customers.FirstOrDefault(Function(c) c.IsActive)  ' Returns Nothing if not found
Dim singleMatch = customers.SingleOrDefault(Function(c) c.Email = email)  ' Throws if >1 match

' Take/Skip (pagination)
Dim page = orders.OrderBy(Function(o) o.Date) _
    .Skip((pageNumber - 1) * pageSize) _
    .Take(pageSize) _
    .ToList()

' Distinct
Dim uniqueCountries = customers.Select(Function(c) c.Country).Distinct().ToList()
```

## LINQ Performance

```vb
' ✓ Deferred execution - query not executed until enumerated
Dim query = customers.Where(Function(c) c.IsActive)  ' Not executed yet
Dim results = query.ToList()  ' Executed here

' ✓ Use AsQueryable for database queries (enables server-side filtering)
Dim query As IQueryable(Of Customer) = dbContext.Customers _
    .Where(Function(c) c.City = "Boston") _
    .OrderBy(Function(c) c.Name)  ' Translated to SQL

' ✗ AVOID - forces entire table into memory before filtering
Dim customers = dbContext.Customers.ToList() _
    .Where(Function(c) c.City = "Boston")  ' Filters in memory - BAD

' ✓ First/FirstOrDefault vs Single/SingleOrDefault
Dim first = customers.FirstOrDefault()  ' Returns first or Nothing, efficient
Dim single = customers.SingleOrDefault()  ' Checks entire sequence for duplicates, slower
```

### docs/strings-and-collections.md

# STRING HANDLING AND COLLECTIONS

> Back to [SKILL.md](../SKILL.md)

---

## STRING HANDLING

### String Comparison

```vb
' ✓ ALWAYS use StringComparison for culture-aware comparisons
If name.Equals("admin", StringComparison.OrdinalIgnoreCase) Then
    GrantAccess()
End If

' String operations with culture
If name.StartsWith("Mr", StringComparison.CurrentCulture) Then
If name.EndsWith(".txt", StringComparison.OrdinalIgnoreCase) Then
Dim index = text.IndexOf("keyword", StringComparison.Ordinal)

' ✗ WRONG - culture-dependent, unpredictable
If name = "admin" Then  ' Uses default comparison
If name.ToLower() = "admin" Then  ' Unnecessary allocation, culture issues
```

### String Building

```vb
' ✓ Use StringBuilder for multiple concatenations
Dim sb As New StringBuilder()
For Each item In items
    sb.AppendLine($"Item: {item.Name}, Price: {item.Price:C}")
Next
Dim result = sb.ToString()

' ✓ String interpolation for simple formatting
Dim message = $"Customer {customer.Name} ordered {order.ItemCount} items totaling {order.Total:C}"

' ✗ AVOID - repeated concatenation in loops (O(n²) performance)
Dim result = ""
For Each item In items
    result &= item.ToString() & vbCrLf  ' Creates new string each iteration
Next
```

### String Constants

```vb
' Use standard VB.NET constants
Dim lines = text.Split({vbCrLf, vbLf}, StringSplitOptions.RemoveEmptyEntries)
Dim path = folder & vbBack & filename  ' Backslash
Dim message = "Line 1" & vbNewLine & "Line 2"  ' Platform-specific newline
```

---

## COLLECTIONS AND ARRAYS

### Choosing Collection Types

```vb
' List(Of T) - default choice for most scenarios
Dim customers As New List(Of Customer)
customers.Add(New Customer())
customers.AddRange(moreCustomers)

' Dictionary(Of TKey, TValue) - fast key-based lookup
Dim customerLookup As New Dictionary(Of Integer, Customer)
customerLookup(123) = customer
If customerLookup.ContainsKey(id) Then
    Dim found = customerLookup(id)
End If

' HashSet(Of T) - unique items, fast Contains
Dim uniqueEmails As New HashSet(Of String)(StringComparer.OrdinalIgnoreCase)
uniqueEmails.Add(email)

' Queue(Of T) - FIFO
Dim processingQueue As New Queue(Of Task)
processingQueue.Enqueue(task)
Dim next = processingQueue.Dequeue()

' Stack(Of T) - LIFO
Dim undoStack As New Stack(Of Command)
undoStack.Push(command)
Dim lastCommand = undoStack.Pop()

' ReadOnlyCollection(Of T) - immutable view
Public ReadOnly Property Items As ReadOnlyCollection(Of String)
    Get
        Return New ReadOnlyCollection(Of String)(_items)
    End Get
End Property

' Array - fixed size, performance critical, interop
Dim buffer(1023) As Byte
Dim matrix(,) As Double = New Double(9, 9) {}  ' 2D array
```

### Collection Initialization

```vb
' Collection initializer
Dim numbers As New List(Of Integer) From {1, 2, 3, 4, 5}
Dim customers As New List(Of Customer) From {
    New Customer With {.Name = "John"},
    New Customer With {.Name = "Jane"}
}

' Dictionary initializer
Dim lookup As New Dictionary(Of String, Integer) From {
    {"one", 1},
    {"two", 2},
    {"three", 3}
}

' Array initializer
Dim primes() As Integer = {2, 3, 5, 7, 11, 13}
```

### docs/types-and-declarations.md

# TYPE SYSTEM AND DECLARATIONS

> Back to [SKILL.md](../SKILL.md)

---

## Variable Declaration

**Always explicit types** (Option Strict On enforced):

```vb
' ✓ CORRECT - explicit types
Dim count As Integer = 0
Dim name As String = "Default"
Dim customer As Customer = Nothing
Dim items As New List(Of String)

' ✓ CORRECT - type inference allowed (Option Infer On)
Dim implicitNumber = 42           ' Integer
Dim implicitString = "Hello"      ' String
Dim implicitList = New List(Of Integer)()

' ✗ WRONG - requires Option Strict Off
Dim x                             ' Object type, slow
Dim y = Nothing                   ' Object type
```

## Multiple Declarations

**One declaration per line** (debugger friendly):

```vb
' ✓ CORRECT
Dim firstName As String
Dim lastName As String
Dim age As Integer

' ✗ WRONG - hard to debug, step through
Dim firstName As String, lastName As String, age As Integer
```

## Field Declarations

```vb
Public Class Repository
    ' Private field with underscore prefix
    Private _connectionString As String
    Private _maxRetries As Integer = 3

    ' Public shared (static) field
    Public Shared ReadOnly DefaultTimeout As Integer = 30

    ' Constant
    Private Const MaxBufferSize As Integer = 8192

    ' ReadOnly field (immutable after constructor)
    Private ReadOnly _logger As ILogger

    Public Sub New(logger As ILogger)
        _logger = logger
    End Sub
End Class
```

## Nullable Types

```vb
' Nullable value types (modern syntax .NET 4.0+)
Dim nullableInt As Integer? = Nothing
Dim nullableDate As Date?

' Check for null
If nullableInt.HasValue Then
    Console.WriteLine(nullableInt.Value)
End If

' Null coalescing
Dim result As Integer = nullableInt.GetValueOrDefault(0)

' Reference types are nullable by default in VB.NET
Dim customer As Customer = Nothing
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "alexwoo-awso",
  "slug": "vbnet-coder-en",
  "displayName": "Vbnet Coder En",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770681439259,
    "commit": "https://github.com/openclaw/skills/commit/370f94b33215bfcc32e43449c94b998eeef5c11f"
  },
  "history": []
}
```

