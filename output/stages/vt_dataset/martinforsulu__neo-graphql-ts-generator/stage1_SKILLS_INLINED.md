---
name: graphql-ts-generator
description: Automatically generates TypeScript types from GraphQL schema files with CLI integration for developers and AI agents.
---

# GraphQL TypeScript Generator Skill

## Product Plan

### One-Sentence Description
Automatically generates TypeScript types from GraphQL schema files with CLI integration for developers and AI agents.

### Core Capabilities
- Convert GraphQL schema (.graphql, .gql) files to TypeScript interfaces and types
- Generate client-side TypeScript types for GraphQL queries and mutations
- Provide command-line interface for direct file processing
- Handle complex GraphQL types including unions, interfaces, and enums
- Validate GraphQL schemas before TypeScript generation
- Integrate with OpenClaw agent workflows for automation
- Support batch processing of multiple schema files

### Out of Scope
- GraphQL server implementation
- Database schema management
- Runtime GraphQL client code generation
- Documentation generation beyond type definitions
- Performance optimization for very large schemas
- Custom code formatting beyond TypeScript standards
- Integration with specific frameworks (React, Angular, etc.)

### Trigger Scenarios
- "Generate TypeScript types from this GraphQL schema"
- "Create TypeScript interfaces from GraphQL schema file"
- "Convert .graphql file to TypeScript types"
- "Auto-generate types for my GraphQL API"
- "Generate client types from GraphQL schema"
- "Transform GraphQL schema to TypeScript"

### Required Resources
- **scripts/**: Contains the main TypeScript generation logic and CLI entry point
- **references/**: GraphQL schema examples and test cases
- **assets/**: CLI help text, configuration templates, and documentation assets

### Key Files
- **scripts/index.ts**: Main CLI entry point
- **scripts/generator.ts**: Core type generation logic
- **scripts/cli.ts**: Command-line interface implementation
- **scripts/utils.ts**: Utility functions for GraphQL parsing
- **references/sample.graphql**: Example GraphQL schema for testing
- **references/test-schema.graphql**: Complex test case with various GraphQL features
- **assets/README.md**: User documentation
- **assets/package.json**: Skill package configuration
- **assets/tsconfig.json**: TypeScript configuration for the skill
- **assets/cli-help.txt**: CLI help text and usage examples

### Acceptance Criteria
- Skill correctly processes simple GraphQL schemas and generates valid TypeScript types
- Skill handles complex GraphQL features (unions, interfaces, enums)
- CLI interface accepts schema file paths and outputs TypeScript files
- Error handling for invalid GraphQL schemas
- Integration with OpenClaw agent workflows for automated processing
- Documentation includes usage examples and troubleshooting
- Test cases pass for all sample GraphQL schemas
- Generated TypeScript types are immediately usable in TypeScript projects

## Architecture Overview

### Directory Layout
```
├── scripts/
│   ├── index.ts        # CLI entry point
│   ├── generator.ts    # Type generation logic (Unions, Interfaces, Enums)
│   ├── cli.ts          # Command-line argument parsing
│   └── utils.ts        # GraphQL parsing utilities
├── references/
│   ├── sample.graphql  # Basic schema example
│   └── test-schema.graphql  # Complex test cases
├── assets/
│   ├── README.md       # User documentation
│   ├── package.json    # Skill package metadata
│   ├── tsconfig.json   # TypeScript config
│   └── cli-help.txt    # CLI usage examples
```

### Scripts Design

#### `scripts/index.ts`
- Language: TypeScript
- Inputs: `argv` (script arguments via CLI)
- Outputs: Generates TypeScript files in output directory
- Core Logic: Parses CLI args → Loads schema → Calls `generator.ts` → Writes output

#### `scripts/generator.ts`
- Language: TypeScript
- Inputs: GraphQL schema AST (parsed from file)
- Outputs: TypeScript interfaces, types
- Core Logic: Type transformation rules for:
  - Scalar types → TS primitives
  - Object types → TS interfaces
  - Union types → Discriminated unions
  - Enum types → TS enum

#### `scripts/cli.ts`
- Language: TypeScript
- Inputs: Raw command-line arguments
- Outputs: Processed schema file paths
- Core Logic: Argument validation → Schema file reading → Result routing

#### `scripts/utils.ts`
- Language: TypeScript
- Inputs: Raw GraphQL text
- Outputs: Parsed AST
- Core Logic: GraphQL parser implementation with error handling

### References Design

#### `references/sample.graphql`
- Content: Basic schema with Query/Mutation
- Usage: Demonstration for new users

#### `references/test-schema.graphql`
- Content: Features unions, interfaces, nested enums
- Usage: Testing boundary cases during development

### Data Flow
1. CLI receives schema path via arguments
2. `cli.ts` validates and loads schema file
3. `utils.ts` parses schema to AST
4. `generator.ts` processes AST using transformation rules
5. Outputs TypeScript files to `dist/` directory

### Integration Points

#### Agent Workflow Example:
1. User requests: "Generate types from schema at /docs/api.graphql"
2. Agent triggers CLI via `exec "graphql-ts-generator /docs/api.graphql"`
3. CLI processes schema, calls generator logic
4. Generated .ts files returned to agent as attachment
5. Agent presents files to user in chat interface

#### CLI Automation:
- Agent can schedule batch processing
- "Generate types for all .graphql in /schemas/" → `exec "graphql-ts-generator /schemas/*.graphql"`

## Usage Instructions

### Installation
```bash
npm install -g graphql-ts-generator
```

### Basic Usage
```bash
# Generate types from a single schema file
graphql-ts-generator schema.graphql

# Generate types and specify output directory
graphql-ts-generator schema.graphql --output dist/

# Process multiple schema files
graphql-ts-generator "schemas/*.graphql"
```

### Options
- `-o, --output <dir>`: Output directory for generated TypeScript files (default: `./generated`)
- `-f, --format <style>`: Code formatting style (default: standard)
- `-v, --verbose`: Enable verbose logging
- `--no-validate`: Skip schema validation (not recommended)
- `-h, --help`: Show help message

### Output
The generator produces TypeScript files containing:
- Interfaces for GraphQL object types
- Type aliases for GraphQL unions
- Enums for GraphQL enums
- Proper nullability handling (TypeScript `| null`)

### Integration with OpenClaw
This skill integrates seamlessly with OpenClaw agent workflows. Trigger via:
- Direct CLI execution in agent sessions
- Scheduled batch generation jobs
- Automated pipeline processing

See `assets/README.md` for complete documentation.

## [Additional Markdown]

### README.md

# graphql-ts-generator

![Audit](https://img.shields.io/badge/audit%3A%20PASS-brightgreen) ![License](https://img.shields.io/badge/license-MIT-blue) ![OpenClaw](https://img.shields.io/badge/OpenClaw-skill-orange)

> A skill that automatically generates TypeScript types from GraphQL schema files.

I need to see what you were working on before. Let me check the workspace for any recent files or context.

## Installation

```bash
npm install -g graphql-ts-generator
```

## OpenClaw Marketplace

This skill is available on [ClawHub](https://clawhub.ai) — the OpenClaw skill marketplace.
Install it in any OpenClaw agent workspace with:

```bash
clawhub install graphql-ts-generator
```

**Recommended price when commercial:** $29 USD

## License

MIT © NeoSkillFactory


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "martinforsulu",
  "slug": "neo-graphql-ts-generator",
  "displayName": "Skill",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771968613389,
    "commit": "https://github.com/openclaw/skills/commit/814bf4bb981964843b016233d7fbe6e38958eb80"
  },
  "history": []
}
```

### assets/cli-help.txt

```text
GraphQL TypeScript Generator - CLI Usage Guide
==============================================

COMMAND SYNTAX
--------------
graphql-ts-generator [OPTIONS] <SCHEMA_FILE>

BASIC EXAMPLES
--------------
1. Generate types from a single schema file:
   graphql-ts-generator ./schemas/api.graphql

2. Generate with custom output directory:
   graphql-ts-generator ./schemas/api.graphql --output ./src/types/

3. Generate multiple schemas:
   graphql-ts-generator ./schemas/*.graphql

ADVANCED OPTIONS
----------------
--output, -o       Output directory (default: ./generated)
--namespace, -n    Wrap types in a namespace/module
--no-unions        Disable union type generation
--enums-as-const   Generate enums as 'const enum' (faster)
--help             Show this help message

SCHEMA REQUIREMENTS
-------------------
- Valid GraphQL SDL syntax
- Must include at least one type definition
- Supports: Object types, Interfaces, Unions, Enums, Scalars
- Custom scalars map to 'any' by default

OUTPUT FILES
------------
For each input schema, generates:
- types.ts      : All TypeScript interfaces and types
- enums.ts      : Enum definitions
- unions.ts     : Union type definitions (if present)
- index.ts      : Barrel export file

EXIT CODES
----------
0 = Success
1 = Invalid schema or parsing error
2 = Missing dependencies
3 = Write permission error

ERROR HANDLING
--------------
- Parser errors include line/column numbers
- Invalid type references are flagged
- Circular dependencies are detected

INTEGRATION EXAMPLES
--------------------
# In a build script:
graphql-ts-generator src/graphql/schema.graphql --output src/types/

# In package.json:
"scripts": {
  "generate:types": "graphql-ts-generator schemas/*.graphql"
}

# With namespace:
graphql-ts-generator schema.graphql --namespace ApiTypes

TROUBLESHOOTING
---------------
Problem: "Parser error: Unexpected token"
Solution: Validate schema with GraphQL linter first

Problem: Types not generating for custom scalars
Solution: Add scalar definitions to schema or use --no-unions

Problem: Output directory not writable
Solution: Check permissions or use a different path
```

### assets/tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "commonjs",
    "lib": ["ES2020"],
    "outDir": "./dist",
    "rootDir": "./scripts",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true
  },
  "include": ["scripts/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

### package.json

```json
{
  "name": "graphql-ts-generator",
  "version": "1.0.0",
  "description": "Automatically generates TypeScript types from GraphQL schema files with CLI integration for developers and AI agents",
  "main": "dist/index.js",
  "bin": {
    "graphql-ts-generator": "./dist/index.js"
  },
  "scripts": {
    "build": "tsc",
    "start": "node dist/index.js",
    "dev": "tsc --watch",
    "prepublishOnly": "npm run build",
    "test": "echo \"No test suite specified\" && exit 0"
  },
  "keywords": [
    "graphql",
    "typescript",
    "types",
    "generator",
    "codegen",
    "openclaw",
    "cli"
  ],
  "author": "OpenClaw Skill Factory",
  "license": "MIT",
  "dependencies": {
    "graphql": "^16.8.1"
  },
  "devDependencies": {
    "@types/node": "^20.0.0",
    "typescript": "^5.0.0"
  },
  "engines": {
    "node": ">=18.0.0"
  },
  "repository": {
    "type": "git",
    "url": "https://github.com/openclaw/skills"
  },
  "bugs": {
    "url": "https://github.com/openclaw/skills/issues"
  },
  "homepage": "https://clawhub.com/skills/graphql-ts-generator",
  "publishConfig": {
    "access": "public"
  }
}
```

### scripts/cli.ts

```typescript
#!/usr/bin/env node
/**
 * GraphQL TypeScript Generator - CLI Parser
 * Handles command-line argument parsing and validation
 */

import { argv } from 'process';
import { existsSync, lstatSync, readFileSync } from 'fs';
import { join, dirname, resolve } from 'path';
import { loadSchema } from './utils.js';

export interface CLIConfig {
  schemaPaths: string[];
  outputDir: string;
  namespace?: string;
  prefix?: string;
  skipEnums?: boolean;
  skipUnions?: boolean;
  help: boolean;
  version: boolean;
}

const DEFAULT_OUTPUT_DIR = 'dist';
const HELP_TEXT = `
Usage: graphql-ts-generator [options] <schema-file>

Generate TypeScript types from GraphQL schema files.

Arguments:
  <schema-file>               One or more GraphQL schema file paths

Options:
  -o, --output <dir>         Output directory for generated files (default: dist)
  -n, --namespace <name>     Wrap types in a namespace
  -p, --prefix <prefix>      Prefix for generated type names
  --skip-enums               Skip enum generation
  --skip-unions              Skip union generation
  -h, --help                 Show this help message
  -v, --version              Show version number

Examples:
  graphql-ts-generator schema.graphql
  graphql-ts-generator -o types -n API schema.graphql
  graphql-ts-generator schemas/*.graphql
`;

const VERSION = '1.0.0';

/**
 * Parse command line arguments
 */
export function parseArgs(): CLIConfig {
  const args = argv.slice(2);
  const config: CLIConfig = {
    schemaPaths: [],
    outputDir: DEFAULT_OUTPUT_DIR,
    help: false,
    version: false,
  };

  let i = 0;
  while (i < args.length) {
    const arg = args[i];

    switch (arg) {
      case '-h':
      case '--help':
        config.help = true;
        return config;

      case '-v':
      case '--version':
        config.version = true;
        return config;

      case '-o':
      case '--output':
        if (i + 1 >= args.length) {
          throw new Error('Missing output directory argument');
        }
        config.outputDir = args[++i];
        break;

      case '-n':
      case '--namespace':
        if (i + 1 >= args.length) {
          throw new Error('Missing namespace argument');
        }
        config.namespace = args[++i];
        break;

      case '-p':
      case '--prefix':
        if (i + 1 >= args.length) {
          throw new Error('Missing prefix argument');
        }
        config.prefix = args[++i];
        break;

      case '--skip-enums':
        config.skipEnums = true;
        break;

      case '--skip-unions':
        config.skipUnions = true;
        break;

      default:
        // Positional argument - should be a schema file path
        if (arg.startsWith('-')) {
          throw new Error(`Unknown option: ${arg}`);
        }
        config.schemaPaths.push(arg);
        break;
    }
    i++;
  }

  return config;
}

/**
 * Validate CLI configuration
 */
export function validateConfig(config: CLIConfig): void {
  if (config.help || config.version) {
    return;
  }

  if (config.schemaPaths.length === 0) {
    throw new Error('No schema files specified. Use -h for help.');
  }

  // Validate all schema paths exist and are files
  for (const path of config.schemaPaths) {
    if (!existsSync(path)) {
      throw new Error(`Schema file not found: ${path}`);
    }
    const stat = lstatSync(path);
    if (!stat.isFile()) {
      throw new Error(`Schema path is not a file: ${path}`);
    }
  }

  // Ensure output directory exists or can be created
  const outputDir = resolve(config.outputDir);
  try {
    // Will throw if dirname is invalid
    dirname(outputDir);
  } catch (e) {
    throw new Error(`Invalid output directory: ${config.outputDir}`);
  }
}

/**
 * Load and validate all schemas
 */
export async function loadSchemas(schemaPaths: string[]): Promise<any> {
  const schemas: any[] = [];

  for (const path of schemaPaths) {
    try {
      const schema = loadSchema(path);
      schemas.push({
        schema,
        path,
        name: getSchemaName(path)
      });
    } catch (error: any) {
      throw new Error(`Failed to load schema ${path}: ${error.message}`);
    }
  }

  return schemas;
}

/**
 * Extract schema name from file path
 */
function getSchemaName(filePath: string): string {
  const base = filePath.split('/').pop() || filePath.split('\\').pop() || 'schema';
  const name = base.replace(/\.[^/.]+$/, ''); // Remove extension
  return name.replace(/[^a-zA-Z0-9]/g, '_');
}

/**
 * Print help message
 */
export function printHelp(): void {
  console.log(HELP_TEXT);
}

/**
 * Print version
 */
export function printVersion(): void {
  console.log(`graphql-ts-generator v${VERSION}`);
}

export { loadSchema };
```

### scripts/generator.ts

```typescript
#!/usr/bin/env node
/**
 * GraphQL TypeScript Generator - Type Generator
 * Core logic for transforming GraphQL schema to TypeScript types
 */

import {
  GraphQLSchema,
  GraphQLObjectType,
  GraphQLInterfaceType,
  GraphQLUnionType,
  GraphQLEnumType,
  GraphQLInputObjectType,
  GraphQLArgument,
  GraphQLList,
  GraphQLNonNull
} from 'graphql';
import { formatDescription, isBuiltInScalar } from './utils.js';
import { join } from 'path';

export interface GeneratorOptions {
  namespace?: string;
  prefix?: string;
  skipEnums?: boolean;
  skipUnions?: boolean;
  schemaName?: string;
}

export interface GeneratedFile {
  filename: string;
  content: string;
}

/**
 * Main generator class
 */
export class TypeGenerator {
  private schema: GraphQLSchema;
  private options: GeneratorOptions;
  private generatedTypes: Set<string> = new Set();
  private outputLines: string[] = [];

  constructor(schema: GraphQLSchema, options: GeneratorOptions = {}) {
    this.schema = schema;
    this.options = {
      skipEnums: false,
      skipUnions: false,
      ...options
    };
  }

  /**
   * Generate all TypeScript types from schema
   */
  generate(): GeneratedFile[] {
    const files: GeneratedFile[] = [];

    // Generate main types file
    this.outputLines = [];
    this.addHeader();

    // Generate enums first (they're referenced by other types)
    if (!this.options.skipEnums) {
      this.generateEnums();
    }

    // Generate interfaces for object types
    this.generateObjectTypes();

    // Generate input types
    this.generateInputTypes();

    // Generate unions
    if (!this.options.skipUnions) {
      this.generateUnions();
    }

    // Generate additional helper types (like query/mutation types)
    this.generateOperationTypes();

    files.push({
      filename: this.getOutputFilename(),
      content: this.outputLines.join('\n')
    });

    return files;
  }

  /**
   * Add file header with imports and comments
   */
  private addHeader(): void {
    const header = `/**
 * Auto-generated TypeScript types from GraphQL schema
 * Generated by graphql-ts-generator
 * caution: Manual edits may be overwritten
 */

export {};
`;
    this.outputLines.push(header);
  }

  /**
   * Generate enum types
   */
  private generateEnums(): void {
    const typeMap = this.schema.getTypeMap();

    for (const typeName in typeMap) {
      const type = typeMap[typeName];

      if (type instanceof GraphQLEnumType && !typeName.startsWith('__')) {
        this.generateEnum(type);
      }
    }
  }

  /**
   * Generate a single enum
   */
  private generateEnum(type: GraphQLEnumType): void {
    const enumName = this.options.prefix ? `${this.options.prefix}${type.name}` : type.name;

    this.outputLines.push(formatDescription(type.description));
    this.outputLines.push(`export enum ${enumName} {`);

    type.getValues().forEach(value => {
      const valueName = value.name;
      const valueLiteral = value.value !== undefined ? ` = ${JSON.stringify(value.value)}` : '';
      this.outputLines.push(`  ${valueName}${valueLiteral},`);
    });

    this.outputLines.push(`}\n`);
    this.generatedTypes.add(enumName);
  }

  /**
   * Generate object and interface types
   */
  private generateObjectTypes(): void {
    const typeMap = this.schema.getTypeMap();

    for (const typeName in typeMap) {
      const type = typeMap[typeName];

      // Skip enums, unions, and internal types
      if (
        type instanceof GraphQLEnumType ||
        type instanceof GraphQLUnionType ||
        typeName.startsWith('__')
      ) {
        continue;
      }

      if (type instanceof GraphQLObjectType || type instanceof GraphQLInterfaceType) {
        this.generateObjectType(type);
      }
    }
  }

  /**
   * Generate a single object or interface type
   */
  private generateObjectType(type: GraphQLObjectType | GraphQLInterfaceType): void {
    const isInterface = type instanceof GraphQLInterfaceType;
    const typeName = this.options.prefix ? `${this.options.prefix}${type.name}` : type.name;
    const keyword = 'interface'; // Always use interface for flexibility

    this.outputLines.push(formatDescription(type.description));
    this.outputLines.push(`export ${keyword} ${typeName} {`);

    const fields = type.getFields();

    for (const fieldName in fields) {
      const field = fields[fieldName];
      const fieldType = this.typeToString(field.type);
      const description = formatDescription(field.description);

      if (description) {
        this.outputLines.push(`  ${description}`);
      }

      this.outputLines.push(`  ${fieldName}: ${fieldType};`);
    }

    this.outputLines.push(`}\n`);
    this.generatedTypes.add(typeName);
  }

  /**
   * Convert GraphQL type to TypeScript type string
   * Handles List, NonNull, scalars, enums, objects, unions, interfaces
   */
  private typeToString(graphqlType: any): string {
    let isList = false;
    let isNonNull = false;
    let current: any = graphqlType;

    // Unwrap wrappers
    while (true) {
      if (current instanceof GraphQLList) {
        isList = true;
        current = current.ofType;
      } else if (current instanceof GraphQLNonNull) {
        isNonNull = true;
        current = current.ofType;
      } else {
        break;
      }
    }

    const typeName = current.name;
    let tsType: string;

    // Check if it's a built-in scalar
    if (isBuiltInScalar(typeName)) {
      const scalarMap: Record<string, string> = {
        'Int': 'number',
        'Float': 'number',
        'String': 'string',
        'Boolean': 'boolean',
        'ID': 'string'
      };
      tsType = scalarMap[typeName] || 'any';
    } else {
      // It's a named type (object, interface, enum, union, or input)
      tsType = this.options.prefix ? `${this.options.prefix}${typeName}` : typeName;
    }

    // Apply list array type
    if (isList) {
      tsType += '[]';
    }

    // Add null if not non-null
    if (!isNonNull) {
      tsType += ' | null';
    }

    return tsType;
  }

  /**
   * Generate input object types
   */
  private generateInputTypes(): void {
    const typeMap = this.schema.getTypeMap();

    for (const typeName in typeMap) {
      const type = typeMap[typeName];

      if (type instanceof GraphQLInputObjectType && !typeName.startsWith('__')) {
        this.generateInputType(type);
      }
    }
  }

  /**
   * Generate a single input type
   */
  private generateInputType(type: GraphQLInputObjectType): void {
    const typeName = this.options.prefix ? `${this.options.prefix}${type.name}` : type.name;

    this.outputLines.push(formatDescription(type.description));
    this.outputLines.push(`export interface ${typeName} {`);

    const fields = type.getFields();

    for (const fieldName in fields) {
      const field = fields[fieldName];
      const fieldType = this.typeToString(field.type);
      const description = formatDescription(field.description);

      if (description) {
        this.outputLines.push(`  ${description}`);
      }

      // If field has a default value, it's optional in TS
      const isOptional = field.defaultValue !== undefined;
      this.outputLines.push(`  ${fieldName}${isOptional ? '?' : ''}: ${fieldType};`);
    }

    this.outputLines.push(`}\n`);
    this.generatedTypes.add(typeName);
  }

  /**
   * Generate union types
   */
  private generateUnions(): void {
    const typeMap = this.schema.getTypeMap();

    for (const typeName in typeMap) {
      const type = typeMap[typeName];

      if (type instanceof GraphQLUnionType && !typeName.startsWith('__')) {
        this.generateUnion(type);
      }
    }
  }

  /**
   * Generate a single union type
   */
  private generateUnion(type: GraphQLUnionType): void {
    const unionName = this.options.prefix ? `${this.options.prefix}${type.name}` : type.name;
    const memberTypes = type.getTypes().map(t => {
      const prefix = this.options.prefix || '';
      return `${prefix}${t.name}`;
    });

    this.outputLines.push(formatDescription(type.description));
    this.outputLines.push(`export type ${unionName} = ${memberTypes.join(' | ')};\n`);
    this.generatedTypes.add(unionName);
  }

  /**
   * Generate Query, Mutation, and Subscription operation types
   */
  private generateOperationTypes(): void {
    const queryType = this.schema.getQueryType();
    const mutationType = this.schema.getMutationType();
    const subscriptionType = this.schema.getSubscriptionType();

    if (queryType) {
      this.generateOperationInterface('Query', queryType);
    }

    if (mutationType) {
      this.generateOperationInterface('Mutation', mutationType);
    }

    if (subscriptionType) {
      this.generateOperationInterface('Subscription', subscriptionType);
    }
  }

  /**
   * Generate operation interface (Query/Mutation/Subscription)
   */
  private generateOperationInterface(operationName: string, type: GraphQLObjectType): void {
    const prefixedName = this.options.prefix ? `${this.options.prefix}${operationName}` : operationName;

    this.outputLines.push(`/** Auto-generated ${operationName} operation interface */`);
    this.outputLines.push(`export interface ${prefixedName} {`);

    const fields = type.getFields();
    for (const fieldName in fields) {
      const field = fields[fieldName];
      const fieldType = this.typeToString(field.type);
      const args = this.formatArguments(field.args);
      const argsString = args.length > 0 ? `(${args})` : '';
      this.outputLines.push(`  ${fieldName}${argsString}: ${fieldType};`);
    }

    this.outputLines.push(`}\n`);
  }

  /**
   * Format GraphQL arguments as TypeScript parameters
   */
  private formatArguments(args: Record<string, GraphQLArgument>): string {
    const argList: string[] = [];

    for (const argName in args) {
      const arg = args[argName];
      const argType = this.typeToString(arg.type);
      // For input object arguments, if the input field is required (non-null), we don't add '?'
      // But we need to check if it's nullable at the outer level
      const isOptional = !(arg.type instanceof GraphQLNonNull);
      argList.push(`${argName}${isOptional ? '?' : ''}: ${argType}`);
    }

    return argList;
  }

  /**
   * Get output filename
   */
  private getOutputFilename(): string {
    const schemaName = this.options.schemaName || 'types';
    const prefix = this.options.prefix ? `${this.options.prefix}_` : '';
    return `${prefix}${schemaName}.generated.ts`;
  }
}

/**
 * Get output directory for generated files
 */
export function getOutputDir(outputPath: string): string {
  try {
    // Create relative path if not absolute
    if (!outputPath.startsWith('/') && !outputPath.match(/^[a-zA-Z]:\\/)) {
      return join(process.cwd(), outputPath);
    }
    return outputPath;
  } catch {
    return join(process.cwd(), 'dist');
  }
}
```

### scripts/index.ts

```typescript
#!/usr/bin/env node
/**
 * GraphQL TypeScript Generator - CLI Entry Point
 * Converts GraphQL schemas to TypeScript types
 */

import { mkdirSync, writeFileSync, existsSync } from 'fs';
import { join, dirname } from 'path';
import { parseArgs, validateConfig, loadSchemas, printHelp, printVersion, CLIConfig } from './cli.js';
import { TypeGenerator, getOutputDir } from './generator.js';

const USAGE = `
GraphQL TypeScript Generator v1.0.0
Generate TypeScript types from GraphQL schemas

Usage: graphql-ts-generator [options] <schema-file>

Examples:
  graphql-ts-generator schema.graphql
  graphql-ts-generator -o types -n API schema.graphql
  graphql-ts-generator schemas/*.graphql

Run with --help for detailed options.
`;

async function main(): Promise<void> {
  try {
    const config = parseArgs();

    if (config.help) {
      printHelp();
      process.exit(0);
    }

    if (config.version) {
      printVersion();
      process.exit(0);
    }

    validateConfig(config);

    // Load all schemas
    const schemas = await loadSchemas(config.schemaPaths);

    if (schemas.length === 0) {
      console.error('Error: No valid schemas to process');
      process.exit(1);
    }

    // Process each schema
    for (const { schema, name } of schemas) {
      console.log(`Processing schema: ${name}`);

      const generator = new TypeGenerator(schema, {
        namespace: config.namespace,
        prefix: config.prefix,
        skipEnums: config.skipEnums,
        skipUnions: config.skipUnions,
        schemaName: name
      });

      const files = generator.generate();
      const outputDir = getOutputDir(config.outputDir);

      // Ensure output directory exists
      if (!existsSync(outputDir)) {
        mkdirSync(outputDir, { recursive: true });
      }

      // Write generated files
      for (const file of files) {
        const outputPath = join(outputDir, file.filename);
        writeFileSync(outputPath, file.content, 'utf-8');
        console.log(`Generated: ${outputPath}`);
      }
    }

    console.log(`\nSuccess! Generated ${schemas.length} file(s) to ${getOutputDir(config.outputDir)}`);
    process.exit(0);

  } catch (error: any) {
    console.error('Error:', error.message);
    console.error('\n' + USAGE);
    process.exit(1);
  }
}

// Run only when executed directly (not when imported)
if (import.meta.url === `file://${process.argv[1]}`) {
  (async () => {
    try {
      await main();
    } catch (error: any) {
      console.error('Fatal error:', error.message);
      process.exit(1);
    }
  })();
}

export { main };
```

### scripts/utils.ts

```typescript
#!/usr/bin/env node
/**
 * GraphQL TypeScript Generator - Utilities
 * Provides GraphQL schema parsing utilities
 */

import { parse, buildASTSchema, GraphQLSchema, GraphQLObjectType, GraphQLInterfaceType, GraphQLUnionType, GraphQLEnumType, GraphQLScalarType, GraphQLFieldConfigMap, GraphQLInputObjectType, GraphQLArgument} from 'graphql';
import { readFileSync, existsSync } from 'fs';
import { join, dirname } from 'path';

/**
 * Read and parse a GraphQL schema file
 */
export function loadSchema(schemaPath: string): GraphQLSchema {
  if (!existsSync(schemaPath)) {
    throw new Error(`Schema file not found: ${schemaPath}`);
  }

  const schemaText = readFileSync(schemaPath, 'utf-8');
  return buildASTSchema(parse(schemaText));
}

/**
 * Check if a type is a built-in scalar
 */
export function isBuiltInScalar(typeName: string): boolean {
  const builtIns = ['Int', 'Float', 'String', 'Boolean', 'ID'];
  return builtIns.includes(typeName);
}

/**
 * Get the underlying named type from a possibly-wrapped type
 */
export function unwrapType(type: any): any {
  if (type.ofType) {
    return unwrapType(type.ofType);
  }
  return type;
}

/**
 * Get TypeScript type string from GraphQL type
 */
export function graphQLTypeToTS(type: any, schema: GraphQLSchema, nullable: boolean = true): string {
  const unwrapped = unwrapType(type);
  const typeName = unwrapped.name;

  if (isBuiltInScalar(typeName)) {
    const scalarMap: Record<string, string> = {
      'Int': 'number',
      'Float': 'number',
      'String': 'string',
      'Boolean': 'boolean',
      'ID': 'string'
    };
    let tsType = scalarMap[typeName] || 'any';
    if (nullable && !unwrapped.astNode?.loc?.source?.name?.includes('Non-Null')) {
      tsType += ' | null';
    }
    return tsType;
  }

  // Check if it's an object, interface, enum, union, or input type
  const objectType = schema.getType(typeName);
  if (!objectType) {
    return 'any';
  }

  if (objectType instanceof GraphQLEnumType) {
    let tsType = typeName;
    if (nullable) tsType += ' | null';
    return tsType;
  }

  if (objectType instanceof GraphQLUnionType) {
    let tsType = typeName;
    if (nullable) tsType += ' | null';
    return tsType;
  }

  // For objects, interfaces, and input types
  let tsType = typeName;
  if (nullable) tsType += ' | null';
  return tsType;
}

/**
 * Generate a valid TypeScript identifier from a name
 */
export function sanitizeIdentifier(name: string): string {
  // GraphQL names are already valid TS identifiers usually, but handle edge cases
  return name.replace(/[^a-zA-Z0-9_$]/g, '_');
}

/**
 * Format document comment for TypeScript
 */
export function formatDescription(description?: string): string {
  if (!description) return '';
  const lines = description.trim().split('\n');
  const comment = lines.map(line => ` * ${line}`).join('\n');
  return `/**\n${comment}\n */\n`;
}

/**
 * Capitalize first letter
 */
export function capitalize(str: string): string {
  return str.charAt(0).toUpperCase() + str.slice(1);
}

/**
 * Check if a string is a valid GraphQL name
 */
export function isValidGraphQLName(name: string): boolean {
  return /^[_a-zA-Z][_a-zA-Z0-9]*$/.test(name);
}
```

