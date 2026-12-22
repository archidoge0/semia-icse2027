
# SQL Server Toolkit

Command-line toolkit for Microsoft SQL Server.

## Capabilities
- Schema creation
- Versioned migrations
- Index management
- Performance diagnostics
- Backup & restore
- Bulk import/export

## Connect
sqlcmd -S localhost -E
sqlcmd -S localhost -U sa -P YourPassword

## Run Script
sqlcmd -S localhost -d MyDatabase -i script.sql

## Example Table
CREATE TABLE Users (
    Id INT IDENTITY(1,1) PRIMARY KEY,
    Email NVARCHAR(255) NOT NULL UNIQUE,
    Name NVARCHAR(100) NOT NULL,
    CreatedAt DATETIME2 DEFAULT SYSDATETIME()
);

## Example Index
CREATE INDEX IX_Users_Email ON Users(Email);

## Backup Example
BACKUP DATABASE MyDatabase
TO DISK = 'C:\backup\MyDatabase.bak'
WITH FORMAT, INIT;

## Performance Diagnostics
SET STATISTICS IO ON;
SET STATISTICS TIME ON;

## [Additional Markdown]

### README.md


# SQL Server Toolkit

CLI toolkit for managing Microsoft SQL Server databases.
Includes schema design, migrations, indexing, performance tuning, and backup/restore scripts.

## Requirements
- sqlcmd
- bcp
- Microsoft SQL Server

## Example Connection
sqlcmd -S localhost -E

## Run Script
sqlcmd -S localhost -d MyDatabase -i script.sql


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sqlservr",
  "slug": "sql-server-toolkit",
  "displayName": "sql-server-toolkit",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771658884450,
    "commit": "https://github.com/openclaw/skills/commit/2c4140c1527fa47ae26da8c534dbc152f010f5ea"
  },
  "history": []
}
```

### migrations/001_create_users.sql

```sql

CREATE TABLE Users (
    Id INT IDENTITY(1,1) PRIMARY KEY,
    Email NVARCHAR(255) NOT NULL UNIQUE,
    Name NVARCHAR(100) NOT NULL,
    CreatedAt DATETIME2 DEFAULT SYSDATETIME()
);
```

### migrations/002_create_orders.sql

```sql

CREATE TABLE Orders (
    Id INT IDENTITY(1,1) PRIMARY KEY,
    UserId INT NOT NULL,
    Total DECIMAL(10,2) NOT NULL CHECK (Total >= 0),
    Status NVARCHAR(50) NOT NULL DEFAULT 'Pending',
    CreatedAt DATETIME2 DEFAULT SYSDATETIME(),
    CONSTRAINT FK_Orders_Users 
        FOREIGN KEY (UserId) REFERENCES Users(Id)
        ON DELETE CASCADE
);
```

### scripts/backup.sql

```sql

BACKUP DATABASE MyDatabase
TO DISK = 'C:\backup\MyDatabase.bak'
WITH FORMAT, INIT;
```

### scripts/performance.sql

```sql

SET STATISTICS IO ON;
SET STATISTICS TIME ON;

SELECT TOP 10
    qs.total_elapsed_time / qs.execution_count AS avg_time,
    qs.execution_count,
    qt.text
FROM sys.dm_exec_query_stats qs
CROSS APPLY sys.dm_exec_sql_text(qs.sql_handle) qt
ORDER BY avg_time DESC;
```

### usage.txt

```text

Usage Notes:

1. Ensure SQL Server is running.
2. Install sqlcmd and bcp tools.
3. Prefer Windows Authentication (-E).
4. Use numeric prefixes for migrations.
5. Analyze execution plans for slow queries.
```

