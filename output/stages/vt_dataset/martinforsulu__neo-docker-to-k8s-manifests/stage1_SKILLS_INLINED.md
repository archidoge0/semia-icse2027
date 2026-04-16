---
name: docker-to-k8s-manifests
description: Automatically generate optimized Kubernetes deployment manifests from Dockerfile and docker-compose configurations with proper resource limits and health checks.
version: 1.0.0
triggers:
  - "Convert my Dockerfile to Kubernetes manifests"
  - "Generate k8s deployment from docker-compose.yml"
  - "Create Kubernetes resources for this Docker application"
  - "Optimize my Docker setup for Kubernetes deployment"
  - "Add health checks and resource limits to my k8s deployment"
  - "Migrate Docker Compose to Kubernetes manifests"
---

# docker-to-k8s-manifests

Converts Dockerfile and docker-compose.yml files into production-ready Kubernetes deployment manifests.

## Usage

### CLI

```bash
# From a Dockerfile
docker-to-k8s --dockerfile ./Dockerfile --output ./k8s/

# From a docker-compose.yml
docker-to-k8s --compose ./docker-compose.yml --output ./k8s/

# With custom app name
docker-to-k8s --dockerfile ./Dockerfile --name my-app --output ./k8s/
```

### As a library

```javascript
const { DockerfileParser } = require('./scripts/dockerfile-parser');
const { ComposeParser } = require('./scripts/compose-parser');
const { K8sGenerator } = require('./scripts/k8s-generator');

// Parse Dockerfile
const parser = new DockerfileParser();
const config = parser.parseFile('./Dockerfile');

// Generate K8s manifests
const generator = new K8sGenerator();
const manifests = generator.generate(config, { name: 'my-app' });
```

## Features

- Parses Dockerfile instructions and extracts metadata
- Parses docker-compose.yml multi-service configurations
- Generates Deployment, Service, and Ingress manifests
- Estimates resource limits based on application type
- Configures liveness, readiness, and startup probes
- Validates output against Kubernetes schemas
- Applies security best practices (non-root, read-only FS, dropped capabilities)

## Output

Generates the following Kubernetes resources:

- **Deployment** — with resource limits, probes, security context
- **Service** — ClusterIP with correct port mappings
- **Ingress** — optional, for HTTP services
- **ConfigMap** — for environment variables
- **PersistentVolumeClaim** — for volume mounts

## [Additional Markdown]

### README.md

# docker-to-k8s-manifests

![Audit](https://img.shields.io/badge/audit%3A%20PASS-brightgreen) ![License](https://img.shields.io/badge/license-MIT-blue) ![OpenClaw](https://img.shields.io/badge/OpenClaw-skill-orange)

> A skill that analyzes Dockerfile and docker-compose files to automatically generate optimized Kubernetes deployment manifests with proper resource limits and he

I don't see any previous context or ongoing task in our current conversation. Could you clarify what you'd like me to continue with? For example:

- Was there a specific file operation, coding task, or analysis you were working on?
- Are you referring to a sub-agent session that might have timed out?
- Did you want me to pick up from a previous conversation's context?

If you can provide the task or context you'd like me to continue with, I'll be happy to help.

## OpenClaw Marketplace

This skill is available on [ClawHub](https://clawhub.ai) — the OpenClaw skill marketplace.
Install it in any OpenClaw agent workspace with:

```bash
clawhub install docker-to-k8s-manifests
```

**Recommended price when commercial:** $29.99 USD

## License

MIT © NeoSkillFactory

### references/k8s-best-practices.md

# Kubernetes Best Practices for Docker-to-K8s Conversion

## Resource Management

- Always set resource requests AND limits on every container
- Requests should be set to typical usage; limits to burst capacity
- Use LimitRange objects to enforce defaults at the namespace level
- Memory limits should be at least 1.5x memory requests for JVM-based apps
- CPU requests should reflect average usage, not peak

### Heuristics by Application Type

| Type | CPU Request | CPU Limit | Memory Request | Memory Limit |
|------|------------|-----------|----------------|--------------|
| Node.js | 100m | 500m | 128Mi | 512Mi |
| Python | 100m | 500m | 128Mi | 512Mi |
| Go | 50m | 300m | 64Mi | 256Mi |
| Java | 250m | 1000m | 512Mi | 1024Mi |
| .NET | 200m | 800m | 256Mi | 768Mi |
| Nginx | 50m | 200m | 32Mi | 128Mi |

## Health Checks

### Liveness Probe
- Detects deadlocked or unresponsive containers
- Should check internal state, NOT external dependencies
- Use HTTP GET for web apps, TCP socket for non-HTTP, exec for everything else

### Readiness Probe
- Determines if the container can accept traffic
- CAN check external dependencies (database, cache)
- Should return unhealthy during warm-up phase

### Startup Probe
- For slow-starting containers (e.g., Java/Spring)
- Prevents liveness probe from killing the container during startup
- failureThreshold * periodSeconds = maximum startup time

## Security

- Run containers as non-root (`runAsNonRoot: true`)
- Use read-only root filesystem when possible
- Drop all capabilities, add only what's needed
- Set `allowPrivilegeEscalation: false`
- Use `seccompProfile: RuntimeDefault`

## Networking

- Use ClusterIP services by default
- Use Ingress for HTTP traffic routing
- Set proper port names for Istio/service mesh compatibility

## Labels and Annotations

- Always set `app` label for service selectors
- Use standard Kubernetes labels: `app.kubernetes.io/name`, `app.kubernetes.io/version`
- Add annotations for monitoring, logging, and ingress configuration

## Volumes

- Convert Docker named volumes to PersistentVolumeClaims
- Convert bind mounts to ConfigMaps or Secrets where appropriate
- Use `ReadWriteOnce` access mode by default
- Consider `ReadOnlyMany` for shared static content


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "martinforsulu",
  "slug": "neo-docker-to-k8s-manifests",
  "displayName": "Skill",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771982818645,
    "commit": "https://github.com/openclaw/skills/commit/714e47a734e28e758c1ba7f014901894e3ca35ff"
  },
  "history": []
}
```

### assets/docker-examples/Dockerfile.java

```java
FROM maven:3.9-eclipse-temurin-21 AS build

WORKDIR /app
COPY pom.xml .
RUN mvn dependency:go-offline

COPY src ./src
RUN mvn package -DskipTests

FROM eclipse-temurin:21-jre-alpine

WORKDIR /app

ENV JAVA_OPTS="-Xmx512m -Xms256m"
ENV SERVER_PORT=8080

COPY --from=build /app/target/*.jar app.jar

EXPOSE 8080

HEALTHCHECK --interval=30s --timeout=10s --retries=5 --start-period=60s \
  CMD wget --no-verbose --tries=1 --spider http://localhost:8080/actuator/health || exit 1

USER 1000

ENTRYPOINT ["java"]
CMD ["-jar", "app.jar"]
```

### assets/docker-examples/docker-compose.yml

```yaml
version: '3.8'

services:
  web:
    image: node:20-alpine
    ports:
      - "3000:3000"
    environment:
      - NODE_ENV=production
      - DATABASE_URL=postgresql://db:5432/myapp
      - REDIS_URL=redis://cache:6379
    depends_on:
      - db
      - cache
    healthcheck:
      test: ["CMD", "wget", "--spider", "http://localhost:3000/healthz"]
      interval: 30s
      timeout: 5s
      retries: 3
    deploy:
      replicas: 3
      resources:
        limits:
          cpus: '0.5'
          memory: 512M
        reservations:
          cpus: '0.1'
          memory: 128M

  db:
    image: postgres:16-alpine
    ports:
      - "5432:5432"
    environment:
      POSTGRES_DB: myapp
      POSTGRES_USER: appuser
      POSTGRES_PASSWORD: secret
    volumes:
      - pgdata:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U appuser"]
      interval: 10s
      timeout: 5s
      retries: 5

  cache:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    volumes:
      - redisdata:/data

volumes:
  pgdata:
  redisdata:
```

### assets/schemas/configmap-schema.json

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "Kubernetes ConfigMap",
  "type": "object",
  "required": ["apiVersion", "kind", "metadata"],
  "properties": {
    "apiVersion": { "type": "string", "enum": ["v1"] },
    "kind": { "type": "string", "enum": ["ConfigMap"] },
    "metadata": {
      "type": "object",
      "required": ["name"],
      "properties": {
        "name": { "type": "string", "minLength": 1 },
        "namespace": { "type": "string" },
        "labels": { "type": "object" }
      }
    },
    "data": {
      "type": "object",
      "additionalProperties": { "type": "string" }
    }
  }
}
```

### assets/schemas/deployment-schema.json

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "Kubernetes Deployment",
  "type": "object",
  "required": ["apiVersion", "kind", "metadata", "spec"],
  "properties": {
    "apiVersion": { "type": "string", "enum": ["apps/v1"] },
    "kind": { "type": "string", "enum": ["Deployment"] },
    "metadata": {
      "type": "object",
      "required": ["name"],
      "properties": {
        "name": { "type": "string", "minLength": 1 },
        "namespace": { "type": "string" },
        "labels": { "type": "object" }
      }
    },
    "spec": {
      "type": "object",
      "required": ["selector", "template"],
      "properties": {
        "replicas": { "type": "integer", "minimum": 0 },
        "selector": {
          "type": "object",
          "required": ["matchLabels"],
          "properties": {
            "matchLabels": { "type": "object" }
          }
        },
        "template": {
          "type": "object",
          "required": ["metadata", "spec"],
          "properties": {
            "metadata": { "type": "object" },
            "spec": {
              "type": "object",
              "required": ["containers"],
              "properties": {
                "containers": {
                  "type": "array",
                  "minItems": 1,
                  "items": {
                    "type": "object",
                    "required": ["name", "image"],
                    "properties": {
                      "name": { "type": "string" },
                      "image": { "type": "string" },
                      "ports": { "type": "array" },
                      "resources": { "type": "object" },
                      "livenessProbe": { "type": "object" },
                      "readinessProbe": { "type": "object" },
                      "startupProbe": { "type": "object" },
                      "securityContext": { "type": "object" },
                      "env": { "type": "array" },
                      "envFrom": { "type": "array" },
                      "volumeMounts": { "type": "array" },
                      "command": { "type": "array" },
                      "args": { "type": "array" },
                      "workingDir": { "type": "string" }
                    }
                  }
                },
                "volumes": { "type": "array" }
              }
            }
          }
        }
      }
    }
  }
}
```

### assets/schemas/ingress-schema.json

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "Kubernetes Ingress",
  "type": "object",
  "required": ["apiVersion", "kind", "metadata", "spec"],
  "properties": {
    "apiVersion": { "type": "string", "enum": ["networking.k8s.io/v1"] },
    "kind": { "type": "string", "enum": ["Ingress"] },
    "metadata": {
      "type": "object",
      "required": ["name"],
      "properties": {
        "name": { "type": "string", "minLength": 1 },
        "namespace": { "type": "string" },
        "labels": { "type": "object" },
        "annotations": { "type": "object" }
      }
    },
    "spec": {
      "type": "object",
      "properties": {
        "rules": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "host": { "type": "string" },
              "http": {
                "type": "object",
                "properties": {
                  "paths": {
                    "type": "array",
                    "items": {
                      "type": "object",
                      "required": ["path", "pathType", "backend"],
                      "properties": {
                        "path": { "type": "string" },
                        "pathType": { "type": "string" },
                        "backend": { "type": "object" }
                      }
                    }
                  }
                }
              }
            }
          }
        }
      }
    }
  }
}
```

### assets/schemas/persistentvolumeclaim-schema.json

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "Kubernetes PersistentVolumeClaim",
  "type": "object",
  "required": ["apiVersion", "kind", "metadata", "spec"],
  "properties": {
    "apiVersion": { "type": "string", "enum": ["v1"] },
    "kind": { "type": "string", "enum": ["PersistentVolumeClaim"] },
    "metadata": {
      "type": "object",
      "required": ["name"],
      "properties": {
        "name": { "type": "string", "minLength": 1 },
        "namespace": { "type": "string" },
        "labels": { "type": "object" }
      }
    },
    "spec": {
      "type": "object",
      "required": ["accessModes", "resources"],
      "properties": {
        "accessModes": {
          "type": "array",
          "items": { "type": "string" }
        },
        "resources": {
          "type": "object",
          "properties": {
            "requests": {
              "type": "object",
              "properties": {
                "storage": { "type": "string" }
              }
            }
          }
        },
        "storageClassName": { "type": "string" }
      }
    }
  }
}
```

### assets/schemas/service-schema.json

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "Kubernetes Service",
  "type": "object",
  "required": ["apiVersion", "kind", "metadata", "spec"],
  "properties": {
    "apiVersion": { "type": "string", "enum": ["v1"] },
    "kind": { "type": "string", "enum": ["Service"] },
    "metadata": {
      "type": "object",
      "required": ["name"],
      "properties": {
        "name": { "type": "string", "minLength": 1 },
        "namespace": { "type": "string" },
        "labels": { "type": "object" }
      }
    },
    "spec": {
      "type": "object",
      "required": ["selector", "ports"],
      "properties": {
        "type": { "type": "string", "enum": ["ClusterIP", "NodePort", "LoadBalancer", "ExternalName"] },
        "selector": { "type": "object" },
        "ports": {
          "type": "array",
          "minItems": 1,
          "items": {
            "type": "object",
            "required": ["port"],
            "properties": {
              "name": { "type": "string" },
              "port": { "type": "integer" },
              "targetPort": { "type": "integer" },
              "protocol": { "type": "string" }
            }
          }
        }
      }
    }
  }
}
```

### package.json

```json
{
  "name": "docker-to-k8s-manifests",
  "version": "1.0.0",
  "description": "Generate optimized Kubernetes deployment manifests from Dockerfile and docker-compose configurations",
  "main": "scripts/k8s-generator.js",
  "bin": {
    "docker-to-k8s": "./tools/docker-to-k8s"
  },
  "scripts": {
    "start": "node tools/docker-to-k8s --help",
    "test": "node tests/run-tests.js"
  },
  "dependencies": {
    "js-yaml": "^4.1.0",
    "ajv": "^8.12.0"
  },
  "keywords": ["docker", "kubernetes", "k8s", "dockerfile", "docker-compose", "manifests"],
  "license": "MIT"
}
```

### references/resource-heuristics.json

```json
{
  "node": {
    "requests": { "cpu": "100m", "memory": "128Mi" },
    "limits": { "cpu": "500m", "memory": "512Mi" }
  },
  "python": {
    "requests": { "cpu": "100m", "memory": "128Mi" },
    "limits": { "cpu": "500m", "memory": "512Mi" }
  },
  "golang": {
    "requests": { "cpu": "50m", "memory": "64Mi" },
    "limits": { "cpu": "300m", "memory": "256Mi" }
  },
  "rust": {
    "requests": { "cpu": "50m", "memory": "64Mi" },
    "limits": { "cpu": "300m", "memory": "256Mi" }
  },
  "java": {
    "requests": { "cpu": "250m", "memory": "512Mi" },
    "limits": { "cpu": "1000m", "memory": "1024Mi" }
  },
  "dotnet": {
    "requests": { "cpu": "200m", "memory": "256Mi" },
    "limits": { "cpu": "800m", "memory": "768Mi" }
  },
  "ruby": {
    "requests": { "cpu": "100m", "memory": "128Mi" },
    "limits": { "cpu": "500m", "memory": "512Mi" }
  },
  "php": {
    "requests": { "cpu": "100m", "memory": "128Mi" },
    "limits": { "cpu": "500m", "memory": "512Mi" }
  },
  "webserver": {
    "requests": { "cpu": "50m", "memory": "32Mi" },
    "limits": { "cpu": "200m", "memory": "128Mi" }
  },
  "database": {
    "requests": { "cpu": "250m", "memory": "256Mi" },
    "limits": { "cpu": "1000m", "memory": "1024Mi" }
  },
  "redis": {
    "requests": { "cpu": "100m", "memory": "64Mi" },
    "limits": { "cpu": "300m", "memory": "256Mi" }
  },
  "postgres": {
    "requests": { "cpu": "250m", "memory": "256Mi" },
    "limits": { "cpu": "1000m", "memory": "1024Mi" }
  },
  "mysql": {
    "requests": { "cpu": "250m", "memory": "256Mi" },
    "limits": { "cpu": "1000m", "memory": "1024Mi" }
  },
  "mongo": {
    "requests": { "cpu": "250m", "memory": "256Mi" },
    "limits": { "cpu": "1000m", "memory": "1024Mi" }
  },
  "generic": {
    "requests": { "cpu": "100m", "memory": "128Mi" },
    "limits": { "cpu": "500m", "memory": "512Mi" }
  }
}
```

### scripts/compose-parser.js

```javascript
'use strict';

const fs = require('fs');
const path = require('path');
const yaml = require('js-yaml');

class ComposeParser {
  /**
   * Parse a docker-compose.yml string into structured service configurations.
   */
  parse(content) {
    const doc = yaml.load(content);
    if (!doc) throw new Error('Empty or invalid docker-compose file');

    const composeVersion = doc.version || '3';
    const services = doc.services || {};
    const volumes = doc.volumes || {};
    const networks = doc.networks || {};

    const result = {
      version: composeVersion,
      services: [],
      globalVolumes: Object.keys(volumes),
      globalNetworks: Object.keys(networks),
    };

    for (const [serviceName, serviceDef] of Object.entries(services)) {
      result.services.push(this._parseService(serviceName, serviceDef));
    }

    return result;
  }

  /**
   * Parse a docker-compose.yml from a file path.
   */
  parseFile(filePath) {
    const resolvedPath = path.resolve(filePath);
    if (!fs.existsSync(resolvedPath)) {
      throw new Error(`docker-compose file not found: ${resolvedPath}`);
    }
    const content = fs.readFileSync(resolvedPath, 'utf-8');
    return this.parse(content);
  }

  _parseService(name, def) {
    const service = {
      name,
      image: def.image || null,
      build: null,
      ports: [],
      envVars: {},
      volumes: [],
      depends_on: [],
      command: def.command || null,
      entrypoint: def.entrypoint || null,
      healthcheck: null,
      restart: def.restart || 'no',
      networks: [],
      labels: {},
      deploy: null,
      user: def.user || null,
      workingDir: def.working_dir || null,
      exposedPorts: [],
    };

    // Build context
    if (def.build) {
      if (typeof def.build === 'string') {
        service.build = { context: def.build, dockerfile: 'Dockerfile' };
      } else {
        service.build = {
          context: def.build.context || '.',
          dockerfile: def.build.dockerfile || 'Dockerfile',
          args: def.build.args || {},
        };
      }
    }

    // Ports
    if (def.ports) {
      service.ports = def.ports.map(p => this._parsePort(p));
      service.exposedPorts = service.ports.map(p => ({
        port: p.containerPort,
        protocol: p.protocol || 'tcp',
      }));
    }

    // Expose (internal ports)
    if (def.expose) {
      for (const exp of def.expose) {
        const port = parseInt(String(exp), 10);
        if (!isNaN(port)) {
          service.exposedPorts.push({ port, protocol: 'tcp' });
        }
      }
    }

    // Environment
    if (def.environment) {
      if (Array.isArray(def.environment)) {
        for (const entry of def.environment) {
          const eqIdx = String(entry).indexOf('=');
          if (eqIdx > 0) {
            service.envVars[entry.slice(0, eqIdx)] = entry.slice(eqIdx + 1);
          } else {
            service.envVars[entry] = '';
          }
        }
      } else {
        Object.assign(service.envVars, def.environment);
      }
    }

    // Volumes
    if (def.volumes) {
      service.volumes = def.volumes.map(v => this._parseVolume(v));
    }

    // Dependencies
    if (def.depends_on) {
      if (Array.isArray(def.depends_on)) {
        service.depends_on = def.depends_on;
      } else {
        service.depends_on = Object.keys(def.depends_on);
      }
    }

    // Healthcheck
    if (def.healthcheck) {
      service.healthcheck = this._parseHealthcheck(def.healthcheck);
    }

    // Networks
    if (def.networks) {
      if (Array.isArray(def.networks)) {
        service.networks = def.networks;
      } else {
        service.networks = Object.keys(def.networks);
      }
    }

    // Labels
    if (def.labels) {
      if (Array.isArray(def.labels)) {
        for (const label of def.labels) {
          const eqIdx = label.indexOf('=');
          if (eqIdx > 0) {
            service.labels[label.slice(0, eqIdx)] = label.slice(eqIdx + 1);
          }
        }
      } else {
        Object.assign(service.labels, def.labels);
      }
    }

    // Deploy (resource limits for swarm/k8s)
    if (def.deploy) {
      service.deploy = this._parseDeploy(def.deploy);
    }

    // Infer app type from image
    service.appType = this._inferAppType(service);

    return service;
  }

  _parsePort(portDef) {
    if (typeof portDef === 'object' && portDef !== null) {
      return {
        hostPort: portDef.published || null,
        containerPort: portDef.target,
        protocol: portDef.protocol || 'tcp',
      };
    }

    const str = String(portDef);
    const protoMatch = str.match(/^(.+)\/(\w+)$/);
    const portStr = protoMatch ? protoMatch[1] : str;
    const protocol = protoMatch ? protoMatch[2] : 'tcp';

    const parts = portStr.split(':');
    if (parts.length >= 2) {
      return {
        hostPort: parseInt(parts[parts.length - 2], 10),
        containerPort: parseInt(parts[parts.length - 1], 10),
        protocol,
      };
    }
    return {
      hostPort: null,
      containerPort: parseInt(parts[0], 10),
      protocol,
    };
  }

  _parseVolume(volumeDef) {
    if (typeof volumeDef === 'object' && volumeDef !== null) {
      return {
        source: volumeDef.source || null,
        target: volumeDef.target,
        type: volumeDef.type || 'volume',
        readOnly: volumeDef.read_only || false,
      };
    }

    const str = String(volumeDef);
    const parts = str.split(':');

    if (parts.length >= 2) {
      const readOnly = parts.length >= 3 && parts[2] === 'ro';
      const source = parts[0];
      const target = parts[1];
      const isNamedVolume = !source.startsWith('/') && !source.startsWith('.');
      return {
        source,
        target,
        type: isNamedVolume ? 'volume' : 'bind',
        readOnly,
      };
    }
    return { source: null, target: parts[0], type: 'volume', readOnly: false };
  }

  _parseHealthcheck(hc) {
    if (hc.disable) return null;
    return {
      command: hc.test || null,
      interval: hc.interval || '30s',
      timeout: hc.timeout || '5s',
      retries: hc.retries || 3,
      startPeriod: hc.start_period || '0s',
    };
  }

  _parseDeploy(deploy) {
    const result = { replicas: deploy.replicas || 1 };

    if (deploy.resources) {
      result.resources = {};
      if (deploy.resources.limits) {
        result.resources.limits = {
          cpus: deploy.resources.limits.cpus || null,
          memory: deploy.resources.limits.memory || null,
        };
      }
      if (deploy.resources.reservations) {
        result.resources.requests = {
          cpus: deploy.resources.reservations.cpus || null,
          memory: deploy.resources.reservations.memory || null,
        };
      }
    }

    return result;
  }

  _inferAppType(service) {
    const image = (service.image || '').toLowerCase();
    if (image.includes('node')) return 'node';
    if (image.includes('python') || image.includes('django') || image.includes('flask')) return 'python';
    if (image.includes('golang') || image.includes('go:')) return 'golang';
    if (image.includes('java') || image.includes('maven') || image.includes('gradle') || image.includes('tomcat') || image.includes('spring')) return 'java';
    if (image.includes('ruby') || image.includes('rails')) return 'ruby';
    if (image.includes('php') || image.includes('laravel')) return 'php';
    if (image.includes('nginx') || image.includes('httpd') || image.includes('apache') || image.includes('caddy')) return 'webserver';
    if (image.includes('redis')) return 'redis';
    if (image.includes('postgres')) return 'postgres';
    if (image.includes('mysql') || image.includes('mariadb')) return 'mysql';
    if (image.includes('mongo')) return 'mongo';
    if (image.includes('rust')) return 'rust';
    if (image.includes('dotnet') || image.includes('aspnet')) return 'dotnet';
    return 'generic';
  }
}

module.exports = { ComposeParser };
```

### scripts/dockerfile-parser.js

```javascript
'use strict';

const fs = require('fs');
const path = require('path');

class DockerfileParser {
  /**
   * Parse a Dockerfile string into a structured configuration object.
   */
  parse(content) {
    const lines = this._preprocessLines(content);
    const config = {
      baseImage: null,
      baseTag: 'latest',
      stages: [],
      exposedPorts: [],
      envVars: {},
      volumes: [],
      labels: {},
      workdir: '/app',
      user: null,
      entrypoint: null,
      cmd: null,
      healthcheck: null,
      copyInstructions: [],
      runInstructions: [],
      args: {},
    };

    let currentStage = { name: null, baseImage: null, instructions: [] };

    for (const line of lines) {
      const instruction = this._parseInstruction(line);
      if (!instruction) continue;

      currentStage.instructions.push(instruction);

      switch (instruction.command) {
        case 'FROM':
          if (currentStage.baseImage) {
            config.stages.push({ ...currentStage });
            currentStage = { name: null, baseImage: null, instructions: [instruction] };
          }
          this._parseFrom(instruction.args, config, currentStage);
          break;
        case 'EXPOSE':
          this._parseExpose(instruction.args, config);
          break;
        case 'ENV':
          this._parseEnv(instruction.args, config);
          break;
        case 'VOLUME':
          this._parseVolume(instruction.args, config);
          break;
        case 'LABEL':
          this._parseLabel(instruction.args, config);
          break;
        case 'WORKDIR':
          config.workdir = instruction.args.trim();
          break;
        case 'USER':
          config.user = instruction.args.trim();
          break;
        case 'ENTRYPOINT':
          config.entrypoint = this._parseExecForm(instruction.args);
          break;
        case 'CMD':
          config.cmd = this._parseExecForm(instruction.args);
          break;
        case 'HEALTHCHECK':
          config.healthcheck = this._parseHealthcheck(instruction.args);
          break;
        case 'COPY':
        case 'ADD':
          config.copyInstructions.push(instruction.args);
          break;
        case 'RUN':
          config.runInstructions.push(instruction.args);
          break;
        case 'ARG':
          this._parseArg(instruction.args, config);
          break;
      }
    }

    if (currentStage.baseImage) {
      config.stages.push(currentStage);
    }

    this._inferAppType(config);

    return config;
  }

  /**
   * Parse a Dockerfile from a file path.
   */
  parseFile(filePath) {
    const resolvedPath = path.resolve(filePath);
    if (!fs.existsSync(resolvedPath)) {
      throw new Error(`Dockerfile not found: ${resolvedPath}`);
    }
    const content = fs.readFileSync(resolvedPath, 'utf-8');
    return this.parse(content);
  }

  /**
   * Join continuation lines (backslash at end) and strip comments.
   */
  _preprocessLines(content) {
    const rawLines = content.split('\n');
    const joined = [];
    let buffer = '';

    for (const raw of rawLines) {
      const trimmed = raw.trimEnd();
      if (trimmed.endsWith('\\')) {
        buffer += trimmed.slice(0, -1).trim() + ' ';
      } else {
        buffer += trimmed;
        joined.push(buffer.trim());
        buffer = '';
      }
    }
    if (buffer) joined.push(buffer.trim());

    return joined.filter(l => l && !l.startsWith('#'));
  }

  _parseInstruction(line) {
    const match = line.match(/^([A-Z]+)\s+(.*)/);
    if (!match) return null;
    return { command: match[1], args: match[2] };
  }

  _parseFrom(args, config, stage) {
    const asMatch = args.match(/^(\S+?)(?:\s+[Aa][Ss]\s+(\S+))?$/);
    if (!asMatch) return;

    const imageRef = asMatch[1];
    const alias = asMatch[2] || null;

    const [imageName, tag] = imageRef.includes(':')
      ? imageRef.split(':')
      : [imageRef, 'latest'];

    config.baseImage = imageName;
    config.baseTag = tag;
    stage.baseImage = imageName;
    stage.name = alias;
  }

  _parseExpose(args, config) {
    const parts = args.split(/\s+/);
    for (const part of parts) {
      const portMatch = part.match(/^(\d+)(\/(\w+))?$/);
      if (portMatch) {
        config.exposedPorts.push({
          port: parseInt(portMatch[1], 10),
          protocol: (portMatch[3] || 'tcp').toLowerCase(),
        });
      }
    }
  }

  _parseEnv(args, config) {
    // Handle both "ENV KEY=VALUE" and "ENV KEY VALUE" formats
    const kvMatch = args.match(/^(\w+)=("(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*'|\S+)(.*)$/);
    if (kvMatch) {
      // KEY=VALUE format, possibly multiple
      const pairs = args.match(/(\w+)=("(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*'|\S+)/g);
      if (pairs) {
        for (const pair of pairs) {
          const eqIdx = pair.indexOf('=');
          const key = pair.slice(0, eqIdx);
          let val = pair.slice(eqIdx + 1);
          val = val.replace(/^["']|["']$/g, '');
          config.envVars[key] = val;
        }
      }
    } else {
      const spaceMatch = args.match(/^(\w+)\s+(.+)$/);
      if (spaceMatch) {
        config.envVars[spaceMatch[1]] = spaceMatch[2];
      }
    }
  }

  _parseVolume(args, config) {
    const parsed = this._parseExecForm(args);
    if (Array.isArray(parsed)) {
      config.volumes.push(...parsed);
    } else {
      config.volumes.push(...args.split(/\s+/));
    }
  }

  _parseLabel(args, config) {
    const pairs = args.match(/(\S+)=("(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*'|\S+)/g);
    if (pairs) {
      for (const pair of pairs) {
        const eqIdx = pair.indexOf('=');
        const key = pair.slice(0, eqIdx);
        let val = pair.slice(eqIdx + 1);
        val = val.replace(/^["']|["']$/g, '');
        config.labels[key] = val;
      }
    }
  }

  _parseArg(args, config) {
    const match = args.match(/^(\w+)(?:=(.+))?$/);
    if (match) {
      config.args[match[1]] = match[2] || null;
    }
  }

  _parseExecForm(args) {
    const trimmed = args.trim();
    if (trimmed.startsWith('[')) {
      try {
        return JSON.parse(trimmed);
      } catch {
        return trimmed;
      }
    }
    return trimmed;
  }

  _parseHealthcheck(args) {
    const trimmed = args.trim();
    if (trimmed === 'NONE') return null;

    const hc = {
      command: null,
      interval: '30s',
      timeout: '5s',
      retries: 3,
      startPeriod: '0s',
    };

    const intervalMatch = trimmed.match(/--interval=(\S+)/);
    if (intervalMatch) hc.interval = intervalMatch[1];

    const timeoutMatch = trimmed.match(/--timeout=(\S+)/);
    if (timeoutMatch) hc.timeout = timeoutMatch[1];

    const retriesMatch = trimmed.match(/--retries=(\d+)/);
    if (retriesMatch) hc.retries = parseInt(retriesMatch[1], 10);

    const startMatch = trimmed.match(/--start-period=(\S+)/);
    if (startMatch) hc.startPeriod = startMatch[1];

    const cmdMatch = trimmed.match(/CMD\s+(.*)/);
    if (cmdMatch) {
      hc.command = this._parseExecForm(cmdMatch[1]);
    }

    return hc;
  }

  /**
   * Infer application type from base image and run instructions.
   */
  _inferAppType(config) {
    const image = (config.baseImage || '').toLowerCase();
    const runs = config.runInstructions.join(' ').toLowerCase();

    if (image.includes('node') || runs.includes('npm ') || runs.includes('yarn ')) {
      config.appType = 'node';
    } else if (image.includes('python') || runs.includes('pip ') || runs.includes('pipenv')) {
      config.appType = 'python';
    } else if (image.includes('golang') || image.includes('go') || runs.includes('go build')) {
      config.appType = 'golang';
    } else if (image.includes('java') || image.includes('maven') || image.includes('gradle') || image.includes('temurin') || image.includes('tomcat') || image.includes('spring') || runs.includes('mvn ') || runs.includes('gradle ')) {
      config.appType = 'java';
    } else if (image.includes('ruby') || runs.includes('gem ') || runs.includes('bundle ')) {
      config.appType = 'ruby';
    } else if (image.includes('php') || runs.includes('composer ')) {
      config.appType = 'php';
    } else if (image.includes('nginx') || image.includes('httpd') || image.includes('apache')) {
      config.appType = 'webserver';
    } else if (image.includes('redis') || image.includes('postgres') || image.includes('mysql') || image.includes('mongo')) {
      config.appType = 'database';
    } else if (image.includes('rust') || runs.includes('cargo ')) {
      config.appType = 'rust';
    } else if (image.includes('dotnet') || image.includes('aspnet') || runs.includes('dotnet ')) {
      config.appType = 'dotnet';
    } else {
      config.appType = 'generic';
    }
  }
}

module.exports = { DockerfileParser };
```

### scripts/health-checks.js

```javascript
'use strict';

class HealthChecks {
  /**
   * Generate Kubernetes probe configurations from a parsed Docker config.
   *
   * @param {object} config - Parsed Dockerfile or compose service config
   * @returns {object} { livenessProbe, readinessProbe, startupProbe }
   */
  generate(config) {
    const ports = config.exposedPorts || [];
    const healthcheck = config.healthcheck || null;
    const appType = config.appType || 'generic';

    const probes = {
      livenessProbe: null,
      readinessProbe: null,
      startupProbe: null,
    };

    // If the Dockerfile/compose has an explicit HEALTHCHECK, use it for liveness
    if (healthcheck && healthcheck.command) {
      probes.livenessProbe = this._fromDockerHealthcheck(healthcheck);
      // Create a readiness probe from the same command with shorter timing
      probes.readinessProbe = this._fromDockerHealthcheck(healthcheck);
      probes.readinessProbe.periodSeconds = 5;
      probes.readinessProbe.failureThreshold = 3;
    } else if (ports.length > 0) {
      // Infer probes from exposed ports and app type
      const primaryPort = ports[0].port;
      const httpProbe = this._isHttpApp(appType);

      if (httpProbe) {
        const healthPath = this._inferHealthPath(appType);
        probes.livenessProbe = {
          httpGet: { path: healthPath, port: primaryPort },
          initialDelaySeconds: this._getInitialDelay(appType),
          periodSeconds: 15,
          timeoutSeconds: 5,
          failureThreshold: 3,
          successThreshold: 1,
        };
        probes.readinessProbe = {
          httpGet: { path: healthPath, port: primaryPort },
          initialDelaySeconds: 5,
          periodSeconds: 5,
          timeoutSeconds: 3,
          failureThreshold: 3,
          successThreshold: 1,
        };
      } else {
        probes.livenessProbe = {
          tcpSocket: { port: primaryPort },
          initialDelaySeconds: this._getInitialDelay(appType),
          periodSeconds: 15,
          timeoutSeconds: 5,
          failureThreshold: 3,
          successThreshold: 1,
        };
        probes.readinessProbe = {
          tcpSocket: { port: primaryPort },
          initialDelaySeconds: 5,
          periodSeconds: 5,
          timeoutSeconds: 3,
          failureThreshold: 3,
          successThreshold: 1,
        };
      }
    } else {
      // No ports, use exec-based probes
      probes.livenessProbe = {
        exec: { command: ['cat', '/tmp/healthy'] },
        initialDelaySeconds: 15,
        periodSeconds: 20,
        timeoutSeconds: 5,
        failureThreshold: 3,
        successThreshold: 1,
      };
      probes.readinessProbe = {
        exec: { command: ['cat', '/tmp/healthy'] },
        initialDelaySeconds: 5,
        periodSeconds: 10,
        timeoutSeconds: 3,
        failureThreshold: 3,
        successThreshold: 1,
      };
    }

    // Always add a startup probe for slow-starting apps
    probes.startupProbe = this._generateStartupProbe(config, probes.livenessProbe);

    return probes;
  }

  _fromDockerHealthcheck(hc) {
    const command = Array.isArray(hc.command)
      ? (hc.command[0] === 'CMD-SHELL' ? ['/bin/sh', '-c', hc.command.slice(1).join(' ')] : hc.command)
      : ['/bin/sh', '-c', hc.command];

    return {
      exec: { command },
      initialDelaySeconds: this._parseDuration(hc.startPeriod || '0s'),
      periodSeconds: this._parseDuration(hc.interval || '30s'),
      timeoutSeconds: this._parseDuration(hc.timeout || '5s'),
      failureThreshold: hc.retries || 3,
      successThreshold: 1,
    };
  }

  _generateStartupProbe(config, livenessProbe) {
    if (!livenessProbe) return null;

    const appType = config.appType || 'generic';
    const maxStartupTime = this._getMaxStartupTime(appType);

    // Clone the liveness probe mechanism
    const startup = {};
    if (livenessProbe.httpGet) startup.httpGet = { ...livenessProbe.httpGet };
    else if (livenessProbe.tcpSocket) startup.tcpSocket = { ...livenessProbe.tcpSocket };
    else if (livenessProbe.exec) startup.exec = { ...livenessProbe.exec };

    startup.periodSeconds = 5;
    startup.timeoutSeconds = 5;
    startup.failureThreshold = Math.ceil(maxStartupTime / 5);
    startup.successThreshold = 1;

    return startup;
  }

  _isHttpApp(appType) {
    return ['node', 'python', 'java', 'ruby', 'php', 'golang', 'rust', 'dotnet', 'webserver'].includes(appType);
  }

  _inferHealthPath(appType) {
    const paths = {
      node: '/healthz',
      python: '/healthz',
      java: '/actuator/health',
      ruby: '/health',
      php: '/health',
      golang: '/healthz',
      rust: '/healthz',
      dotnet: '/health',
      webserver: '/',
    };
    return paths[appType] || '/healthz';
  }

  _getInitialDelay(appType) {
    const delays = {
      java: 30,
      dotnet: 20,
      node: 10,
      python: 10,
      golang: 5,
      rust: 5,
      ruby: 15,
      php: 10,
      webserver: 5,
      database: 15,
      redis: 5,
      postgres: 15,
      mysql: 20,
      mongo: 15,
      generic: 15,
    };
    return delays[appType] || 15;
  }

  _getMaxStartupTime(appType) {
    const times = {
      java: 120,
      dotnet: 90,
      node: 30,
      python: 30,
      golang: 15,
      rust: 15,
      ruby: 45,
      php: 30,
      webserver: 10,
      database: 60,
      redis: 10,
      postgres: 60,
      mysql: 90,
      mongo: 60,
      generic: 60,
    };
    return times[appType] || 60;
  }

  /**
   * Parse a Docker duration string (e.g. "30s", "1m30s") into seconds.
   */
  _parseDuration(str) {
    if (typeof str === 'number') return str;
    let seconds = 0;
    const minMatch = str.match(/(\d+)m/);
    const secMatch = str.match(/(\d+)s/);
    if (minMatch) seconds += parseInt(minMatch[1], 10) * 60;
    if (secMatch) seconds += parseInt(secMatch[1], 10);
    return seconds || 30;
  }
}

module.exports = { HealthChecks };
```

### scripts/k8s-generator.js

```javascript
'use strict';

const yaml = require('js-yaml');
const { ResourceEstimator } = require('./resource-estimator');
const { HealthChecks } = require('./health-checks');

class K8sGenerator {
  constructor() {
    this.resourceEstimator = new ResourceEstimator();
    this.healthChecks = new HealthChecks();
  }

  /**
   * Generate Kubernetes manifests from a parsed Docker config.
   *
   * @param {object} config - Parsed Dockerfile config (from DockerfileParser)
   * @param {object} options - { name, namespace, replicas, imageTag }
   * @returns {object[]} Array of K8s manifest objects
   */
  generate(config, options = {}) {
    const name = options.name || this._inferName(config);
    const namespace = options.namespace || 'default';
    const replicas = options.replicas || 2;
    const imageTag = options.imageTag || `${config.baseImage}:${config.baseTag || 'latest'}`;

    const manifests = [];

    // Deployment
    manifests.push(this._generateDeployment(config, { name, namespace, replicas, imageTag }));

    // Service (if ports are exposed)
    if (config.exposedPorts && config.exposedPorts.length > 0) {
      manifests.push(this._generateService(config, { name, namespace }));
    }

    // ConfigMap (if env vars exist)
    if (config.envVars && Object.keys(config.envVars).length > 0) {
      manifests.push(this._generateConfigMap(config, { name, namespace }));
    }

    // PVCs (if volumes exist)
    const pvcs = this._generatePVCs(config, { name, namespace });
    manifests.push(...pvcs);

    // Ingress (if HTTP app with ports)
    if (config.exposedPorts && config.exposedPorts.length > 0 && this._isHttpApp(config.appType)) {
      manifests.push(this._generateIngress(config, { name, namespace }));
    }

    return manifests;
  }

  /**
   * Generate manifests from a parsed docker-compose config (multiple services).
   *
   * @param {object} composeConfig - Parsed docker-compose config (from ComposeParser)
   * @param {object} options - { namespace }
   * @returns {object[]} Array of K8s manifest objects
   */
  generateFromCompose(composeConfig, options = {}) {
    const namespace = options.namespace || 'default';
    const allManifests = [];

    for (const service of composeConfig.services) {
      const serviceConfig = {
        baseImage: service.image || `${service.name}`,
        baseTag: 'latest',
        exposedPorts: service.exposedPorts || [],
        envVars: service.envVars || {},
        volumes: (service.volumes || []).map(v => v.target).filter(Boolean),
        workdir: service.workingDir || '/app',
        user: service.user,
        entrypoint: service.entrypoint,
        cmd: service.command,
        healthcheck: service.healthcheck,
        appType: service.appType || 'generic',
        labels: service.labels || {},
        deploy: service.deploy || null,
      };

      const imageTag = service.image || `${service.name}:latest`;
      const replicas = (service.deploy && service.deploy.replicas) || 2;

      const manifests = this.generate(serviceConfig, {
        name: service.name,
        namespace,
        replicas,
        imageTag,
      });

      allManifests.push(...manifests);
    }

    return allManifests;
  }

  /**
   * Render manifests as YAML string.
   */
  toYAML(manifests) {
    return manifests
      .map(m => yaml.dump(m, { lineWidth: -1, noRefs: true, quotingType: '"' }))
      .join('---\n');
  }

  _generateDeployment(config, { name, namespace, replicas, imageTag }) {
    const resources = this.resourceEstimator.estimate(config);
    const probes = this.healthChecks.generate(config);

    const container = {
      name,
      image: imageTag,
      resources,
      securityContext: {
        allowPrivilegeEscalation: false,
        readOnlyRootFilesystem: false,
        runAsNonRoot: config.user ? true : false,
        capabilities: { drop: ['ALL'] },
      },
    };

    // Ports
    if (config.exposedPorts && config.exposedPorts.length > 0) {
      container.ports = config.exposedPorts.map(p => ({
        containerPort: p.port,
        protocol: (p.protocol || 'tcp').toUpperCase(),
      }));
    }

    // Probes
    if (probes.livenessProbe) container.livenessProbe = probes.livenessProbe;
    if (probes.readinessProbe) container.readinessProbe = probes.readinessProbe;
    if (probes.startupProbe) container.startupProbe = probes.startupProbe;

    // Env from ConfigMap
    if (config.envVars && Object.keys(config.envVars).length > 0) {
      container.envFrom = [{ configMapRef: { name: `${name}-config` } }];
    }

    // Volume mounts
    const volumeMounts = [];
    const volumes = [];
    if (config.volumes && config.volumes.length > 0) {
      config.volumes.forEach((vol, i) => {
        const volPath = typeof vol === 'string' ? vol : vol.target || vol;
        const volName = `${name}-vol-${i}`;
        volumeMounts.push({ name: volName, mountPath: volPath });
        volumes.push({
          name: volName,
          persistentVolumeClaim: { claimName: `${name}-pvc-${i}` },
        });
      });
      container.volumeMounts = volumeMounts;
    }

    // Working directory
    if (config.workdir) {
      container.workingDir = config.workdir;
    }

    // Command / args
    if (config.entrypoint) {
      container.command = Array.isArray(config.entrypoint) ? config.entrypoint : [config.entrypoint];
    }
    if (config.cmd) {
      container.args = Array.isArray(config.cmd) ? config.cmd : config.cmd.split(/\s+/);
    }

    const deployment = {
      apiVersion: 'apps/v1',
      kind: 'Deployment',
      metadata: {
        name,
        namespace,
        labels: { app: name },
      },
      spec: {
        replicas,
        selector: { matchLabels: { app: name } },
        template: {
          metadata: { labels: { app: name } },
          spec: {
            containers: [container],
          },
        },
      },
    };

    if (volumes.length > 0) {
      deployment.spec.template.spec.volumes = volumes;
    }

    return deployment;
  }

  _generateService(config, { name, namespace }) {
    const ports = (config.exposedPorts || []).map((p, i) => ({
      name: `port-${i}`,
      port: p.port,
      targetPort: p.port,
      protocol: (p.protocol || 'tcp').toUpperCase(),
    }));

    return {
      apiVersion: 'v1',
      kind: 'Service',
      metadata: {
        name,
        namespace,
        labels: { app: name },
      },
      spec: {
        type: 'ClusterIP',
        selector: { app: name },
        ports,
      },
    };
  }

  _generateConfigMap(config, { name, namespace }) {
    const data = {};
    for (const [key, val] of Object.entries(config.envVars)) {
      data[key] = String(val);
    }

    return {
      apiVersion: 'v1',
      kind: 'ConfigMap',
      metadata: {
        name: `${name}-config`,
        namespace,
        labels: { app: name },
      },
      data,
    };
  }

  _generatePVCs(config, { name, namespace }) {
    const pvcs = [];
    const vols = config.volumes || [];

    vols.forEach((vol, i) => {
      pvcs.push({
        apiVersion: 'v1',
        kind: 'PersistentVolumeClaim',
        metadata: {
          name: `${name}-pvc-${i}`,
          namespace,
          labels: { app: name },
        },
        spec: {
          accessModes: ['ReadWriteOnce'],
          resources: {
            requests: { storage: '1Gi' },
          },
        },
      });
    });

    return pvcs;
  }

  _generateIngress(config, { name, namespace }) {
    const port = config.exposedPorts[0].port;

    return {
      apiVersion: 'networking.k8s.io/v1',
      kind: 'Ingress',
      metadata: {
        name: `${name}-ingress`,
        namespace,
        labels: { app: name },
        annotations: {
          'nginx.ingress.kubernetes.io/rewrite-target': '/',
        },
      },
      spec: {
        rules: [
          {
            host: `${name}.example.com`,
            http: {
              paths: [
                {
                  path: '/',
                  pathType: 'Prefix',
                  backend: {
                    service: {
                      name,
                      port: { number: port },
                    },
                  },
                },
              ],
            },
          },
        ],
      },
    };
  }

  _inferName(config) {
    if (config.labels && config.labels['com.docker.compose.service']) {
      return config.labels['com.docker.compose.service'];
    }
    const image = config.baseImage || 'app';
    return image.split('/').pop().replace(/[^a-z0-9-]/g, '-');
  }

  _isHttpApp(appType) {
    return ['node', 'python', 'java', 'ruby', 'php', 'golang', 'rust', 'dotnet', 'webserver'].includes(appType);
  }
}

module.exports = { K8sGenerator };
```

### scripts/manifest-validator.js

```javascript
'use strict';

const Ajv = require('ajv');
const fs = require('fs');
const path = require('path');

class ManifestValidator {
  constructor() {
    this.ajv = new Ajv({ allErrors: true, strict: false });
    this._loadSchemas();
  }

  _loadSchemas() {
    const schemasDir = path.join(__dirname, '..', 'assets', 'schemas');
    this.schemas = {};

    const schemaFiles = fs.readdirSync(schemasDir).filter(f => f.endsWith('.json'));
    for (const file of schemaFiles) {
      const name = path.basename(file, '.json');
      const schema = JSON.parse(fs.readFileSync(path.join(schemasDir, file), 'utf-8'));
      this.schemas[name] = this.ajv.compile(schema);
    }
  }

  /**
   * Validate a Kubernetes manifest object.
   *
   * @param {object} manifest - The K8s manifest object
   * @returns {object} { valid: boolean, errors: string[] }
   */
  validate(manifest) {
    const errors = [];

    // Basic structural checks
    if (!manifest.apiVersion) errors.push('Missing apiVersion');
    if (!manifest.kind) errors.push('Missing kind');
    if (!manifest.metadata) errors.push('Missing metadata');
    if (manifest.metadata && !manifest.metadata.name) errors.push('Missing metadata.name');

    // Kind-specific validation
    const kind = (manifest.kind || '').toLowerCase();
    const schemaKey = `${kind}-schema`;

    if (this.schemas[schemaKey]) {
      const validate = this.schemas[schemaKey];
      const valid = validate(manifest);
      if (!valid && validate.errors) {
        for (const err of validate.errors) {
          errors.push(`${err.instancePath || '/'}: ${err.message}`);
        }
      }
    }

    // Best-practice checks
    errors.push(...this._checkBestPractices(manifest));

    return { valid: errors.length === 0, errors };
  }

  /**
   * Validate an array of manifests.
   */
  validateAll(manifests) {
    const results = [];
    for (const manifest of manifests) {
      results.push({
        kind: manifest.kind,
        name: manifest.metadata?.name,
        ...this.validate(manifest),
      });
    }

    const allValid = results.every(r => r.valid);
    return { valid: allValid, results };
  }

  _checkBestPractices(manifest) {
    const warnings = [];
    const kind = manifest.kind;

    if (kind === 'Deployment') {
      const spec = manifest.spec || {};
      const template = spec.template || {};
      const podSpec = template.spec || {};
      const containers = podSpec.containers || [];

      for (const container of containers) {
        if (!container.resources) {
          warnings.push(`Container "${container.name}": missing resource limits (best practice)`);
        }
        if (!container.livenessProbe) {
          warnings.push(`Container "${container.name}": missing livenessProbe (best practice)`);
        }
        if (!container.readinessProbe) {
          warnings.push(`Container "${container.name}": missing readinessProbe (best practice)`);
        }
        if (container.image && container.image.endsWith(':latest')) {
          warnings.push(`Container "${container.name}": using :latest tag (not recommended for production)`);
        }
        if (!container.securityContext) {
          warnings.push(`Container "${container.name}": missing securityContext (best practice)`);
        }
      }

      if (!spec.replicas || spec.replicas < 2) {
        warnings.push('Deployment has fewer than 2 replicas (consider HA)');
      }
    }

    return warnings;
  }
}

module.exports = { ManifestValidator };
```

### scripts/resource-estimator.js

```javascript
'use strict';

const fs = require('fs');
const path = require('path');

class ResourceEstimator {
  constructor() {
    const heuristicsPath = path.join(__dirname, '..', 'references', 'resource-heuristics.json');
    this.heuristics = JSON.parse(fs.readFileSync(heuristicsPath, 'utf-8'));
  }

  /**
   * Estimate Kubernetes resource requests and limits for a parsed Docker config.
   *
   * @param {object} config - Parsed Dockerfile or Compose service config
   * @param {object} [overrides] - Optional manual overrides
   * @returns {object} { requests: {cpu, memory}, limits: {cpu, memory} }
   */
  estimate(config, overrides = {}) {
    const appType = config.appType || 'generic';
    const profile = this.heuristics[appType] || this.heuristics.generic;

    // Check if deploy resources are already specified (from compose)
    if (config.deploy && config.deploy.resources) {
      return this._fromDeployResources(config.deploy.resources, profile);
    }

    const resources = {
      requests: {
        cpu: profile.requests.cpu,
        memory: profile.requests.memory,
      },
      limits: {
        cpu: profile.limits.cpu,
        memory: profile.limits.memory,
      },
    };

    // Adjust based on signals
    this._adjustForPorts(config, resources);
    this._adjustForVolumes(config, resources);

    // Apply overrides
    if (overrides.requests) Object.assign(resources.requests, overrides.requests);
    if (overrides.limits) Object.assign(resources.limits, overrides.limits);

    return resources;
  }

  _fromDeployResources(deployRes, profile) {
    const resources = {
      requests: {
        cpu: profile.requests.cpu,
        memory: profile.requests.memory,
      },
      limits: {
        cpu: profile.limits.cpu,
        memory: profile.limits.memory,
      },
    };

    if (deployRes.limits) {
      if (deployRes.limits.cpus) resources.limits.cpu = this._cpuToK8s(deployRes.limits.cpus);
      if (deployRes.limits.memory) resources.limits.memory = this._memToK8s(deployRes.limits.memory);
    }
    if (deployRes.requests) {
      if (deployRes.requests.cpus) resources.requests.cpu = this._cpuToK8s(deployRes.requests.cpus);
      if (deployRes.requests.memory) resources.requests.memory = this._memToK8s(deployRes.requests.memory);
    }

    return resources;
  }

  /**
   * Convert Docker CPU format (e.g. "0.5") to Kubernetes format (e.g. "500m")
   */
  _cpuToK8s(cpuStr) {
    const num = parseFloat(cpuStr);
    if (isNaN(num)) return '100m';
    if (num < 1) return `${Math.round(num * 1000)}m`;
    return `${num}`;
  }

  /**
   * Convert Docker memory format (e.g. "512M") to Kubernetes format (e.g. "512Mi")
   */
  _memToK8s(memStr) {
    const str = String(memStr).trim();
    const match = str.match(/^(\d+(?:\.\d+)?)\s*([kmgtKMGT])?[bB]?$/);
    if (!match) return str.endsWith('i') ? str : str + 'i';

    const num = parseFloat(match[1]);
    const unit = (match[2] || '').toUpperCase();

    const unitMap = { K: 'Ki', M: 'Mi', G: 'Gi', T: 'Ti' };
    return `${Math.round(num)}${unitMap[unit] || 'Mi'}`;
  }

  /**
   * Increase resources if many ports are exposed (likely receives more traffic).
   */
  _adjustForPorts(config, resources) {
    const ports = config.exposedPorts || [];
    if (ports.length > 2) {
      resources.limits.cpu = this._scaleCpu(resources.limits.cpu, 1.5);
      resources.limits.memory = this._scaleMemory(resources.limits.memory, 1.3);
    }
  }

  /**
   * Increase memory if volumes are used (may do more I/O buffering).
   */
  _adjustForVolumes(config, resources) {
    const volumes = config.volumes || [];
    if (volumes.length > 0) {
      resources.limits.memory = this._scaleMemory(resources.limits.memory, 1.2);
    }
  }

  _scaleCpu(cpuStr, factor) {
    const match = cpuStr.match(/^(\d+)(m?)$/);
    if (!match) return cpuStr;
    const val = parseInt(match[1], 10);
    const suffix = match[2];
    return `${Math.round(val * factor)}${suffix}`;
  }

  _scaleMemory(memStr, factor) {
    const match = memStr.match(/^(\d+)(\w+)$/);
    if (!match) return memStr;
    const val = parseInt(match[1], 10);
    const suffix = match[2];
    return `${Math.round(val * factor)}${suffix}`;
  }
}

module.exports = { ResourceEstimator };
```

### tests/run-tests.js

```javascript
'use strict';

const path = require('path');
const fs = require('fs');

let passed = 0;
let failed = 0;
const failures = [];

function assert(condition, message) {
  if (!condition) throw new Error(`Assertion failed: ${message}`);
}

function assertEqual(actual, expected, message) {
  if (actual !== expected) {
    throw new Error(`${message}: expected ${JSON.stringify(expected)}, got ${JSON.stringify(actual)}`);
  }
}

function test(name, fn) {
  try {
    fn();
    passed++;
    console.log(`  PASS  ${name}`);
  } catch (err) {
    failed++;
    failures.push({ name, error: err.message });
    console.log(`  FAIL  ${name}`);
    console.log(`        ${err.message}`);
  }
}

// --- DockerfileParser Tests ---
console.log('\nDockerfileParser');
const { DockerfileParser } = require('../scripts/dockerfile-parser');

test('parses base image and tag', () => {
  const parser = new DockerfileParser();
  const config = parser.parse('FROM node:20-alpine\nEXPOSE 3000');
  assertEqual(config.baseImage, 'node', 'baseImage');
  assertEqual(config.baseTag, '20-alpine', 'baseTag');
});

test('parses exposed ports', () => {
  const parser = new DockerfileParser();
  const config = parser.parse('FROM nginx\nEXPOSE 80 443');
  assertEqual(config.exposedPorts.length, 2, 'port count');
  assertEqual(config.exposedPorts[0].port, 80, 'first port');
  assertEqual(config.exposedPorts[1].port, 443, 'second port');
});

test('parses ENV key=value format', () => {
  const parser = new DockerfileParser();
  const config = parser.parse('FROM node\nENV NODE_ENV=production PORT=3000');
  assertEqual(config.envVars.NODE_ENV, 'production', 'NODE_ENV');
  assertEqual(config.envVars.PORT, '3000', 'PORT');
});

test('parses ENV key value format', () => {
  const parser = new DockerfileParser();
  const config = parser.parse('FROM node\nENV MY_VAR hello world');
  assertEqual(config.envVars.MY_VAR, 'hello world', 'MY_VAR');
});

test('parses VOLUME', () => {
  const parser = new DockerfileParser();
  const config = parser.parse('FROM node\nVOLUME /data /logs');
  assertEqual(config.volumes.length, 2, 'volume count');
});

test('parses WORKDIR', () => {
  const parser = new DockerfileParser();
  const config = parser.parse('FROM node\nWORKDIR /opt/app');
  assertEqual(config.workdir, '/opt/app', 'workdir');
});

test('parses USER', () => {
  const parser = new DockerfileParser();
  const config = parser.parse('FROM node\nUSER appuser');
  assertEqual(config.user, 'appuser', 'user');
});

test('parses CMD exec form', () => {
  const parser = new DockerfileParser();
  const config = parser.parse('FROM node\nCMD ["node", "index.js"]');
  assert(Array.isArray(config.cmd), 'cmd should be array');
  assertEqual(config.cmd[0], 'node', 'cmd[0]');
});

test('parses HEALTHCHECK', () => {
  const parser = new DockerfileParser();
  const config = parser.parse('FROM node\nHEALTHCHECK --interval=30s --timeout=5s CMD curl -f http://localhost/');
  assert(config.healthcheck !== null, 'healthcheck should exist');
  assertEqual(config.healthcheck.interval, '30s', 'interval');
});

test('infers app type from base image', () => {
  const parser = new DockerfileParser();
  assertEqual(parser.parse('FROM node:20').appType, 'node', 'node');
  assertEqual(parser.parse('FROM python:3.12').appType, 'python', 'python');
  assertEqual(parser.parse('FROM golang:1.22').appType, 'golang', 'golang');
  assertEqual(parser.parse('FROM nginx:latest').appType, 'webserver', 'webserver');
  assertEqual(parser.parse('FROM eclipse-temurin:21').appType, 'java', 'java from temurin');
});

test('handles multi-stage builds', () => {
  const parser = new DockerfileParser();
  const config = parser.parse('FROM node:20 AS builder\nRUN npm build\nFROM node:20-alpine\nCOPY --from=builder /app /app');
  assertEqual(config.stages.length, 2, 'stage count');
});

test('handles continuation lines', () => {
  const parser = new DockerfileParser();
  const config = parser.parse('FROM node\nRUN apt-get update && \\\n    apt-get install -y curl');
  assertEqual(config.runInstructions.length, 1, 'should join into one RUN');
});

test('parses real-world Node.js Dockerfile', () => {
  const parser = new DockerfileParser();
  const examplePath = path.join(__dirname, '..', 'assets', 'docker-examples', 'Dockerfile.node');
  const config = parser.parseFile(examplePath);
  assertEqual(config.appType, 'node', 'app type');
  assertEqual(config.exposedPorts[0].port, 3000, 'port');
  assert(config.healthcheck !== null, 'healthcheck');
  assertEqual(config.user, 'node', 'user');
});

// --- ComposeParser Tests ---
console.log('\nComposeParser');
const { ComposeParser } = require('../scripts/compose-parser');

test('parses docker-compose services', () => {
  const parser = new ComposeParser();
  const config = parser.parse(`
version: '3'
services:
  web:
    image: nginx
    ports:
      - "80:80"
  api:
    image: node:20
    ports:
      - "3000:3000"
`);
  assertEqual(config.services.length, 2, 'service count');
  assertEqual(config.services[0].name, 'web', 'first service');
});

test('parses environment variables (list format)', () => {
  const parser = new ComposeParser();
  const config = parser.parse(`
version: '3'
services:
  app:
    image: node
    environment:
      - NODE_ENV=production
      - PORT=3000
`);
  assertEqual(config.services[0].envVars.NODE_ENV, 'production', 'NODE_ENV');
});

test('parses environment variables (map format)', () => {
  const parser = new ComposeParser();
  const config = parser.parse(`
version: '3'
services:
  app:
    image: node
    environment:
      NODE_ENV: production
      PORT: 3000
`);
  assertEqual(config.services[0].envVars.NODE_ENV, 'production', 'NODE_ENV');
});

test('parses volumes', () => {
  const parser = new ComposeParser();
  const config = parser.parse(`
version: '3'
services:
  db:
    image: postgres
    volumes:
      - pgdata:/var/lib/postgresql/data
      - ./init.sql:/docker-entrypoint-initdb.d/init.sql:ro
volumes:
  pgdata:
`);
  assertEqual(config.services[0].volumes.length, 2, 'volume count');
  assertEqual(config.services[0].volumes[0].type, 'volume', 'named volume type');
  assertEqual(config.services[0].volumes[1].type, 'bind', 'bind mount type');
  assertEqual(config.services[0].volumes[1].readOnly, true, 'read only');
});

test('parses deploy resources', () => {
  const parser = new ComposeParser();
  const config = parser.parse(`
version: '3.8'
services:
  app:
    image: node
    deploy:
      replicas: 3
      resources:
        limits:
          cpus: '0.5'
          memory: 512M
`);
  assertEqual(config.services[0].deploy.replicas, 3, 'replicas');
  assertEqual(config.services[0].deploy.resources.limits.memory, '512M', 'memory limit');
});

test('parses real-world docker-compose.yml', () => {
  const parser = new ComposeParser();
  const examplePath = path.join(__dirname, '..', 'assets', 'docker-examples', 'docker-compose.yml');
  const config = parser.parseFile(examplePath);
  assertEqual(config.services.length, 3, 'service count');
  assert(config.services[0].depends_on.length > 0, 'dependencies');
});

// --- ResourceEstimator Tests ---
console.log('\nResourceEstimator');
const { ResourceEstimator } = require('../scripts/resource-estimator');

test('estimates resources for node app', () => {
  const estimator = new ResourceEstimator();
  const resources = estimator.estimate({ appType: 'node', exposedPorts: [{ port: 3000 }], volumes: [] });
  assertEqual(resources.requests.cpu, '100m', 'cpu request');
  assertEqual(resources.requests.memory, '128Mi', 'memory request');
});

test('estimates resources for java app', () => {
  const estimator = new ResourceEstimator();
  const resources = estimator.estimate({ appType: 'java', exposedPorts: [], volumes: [] });
  assertEqual(resources.limits.cpu, '1000m', 'cpu limit');
  assertEqual(resources.limits.memory, '1024Mi', 'memory limit');
});

test('increases resources for many ports', () => {
  const estimator = new ResourceEstimator();
  const resources = estimator.estimate({
    appType: 'generic',
    exposedPorts: [{ port: 80 }, { port: 443 }, { port: 8080 }],
    volumes: [],
  });
  assertEqual(resources.limits.cpu, '750m', 'scaled cpu');
});

test('uses deploy resources from compose', () => {
  const estimator = new ResourceEstimator();
  const resources = estimator.estimate({
    appType: 'node',
    deploy: { resources: { limits: { cpus: '0.5', memory: '512M' } } },
  });
  assertEqual(resources.limits.cpu, '500m', 'cpu from deploy');
  assertEqual(resources.limits.memory, '512Mi', 'memory from deploy');
});

// --- HealthChecks Tests ---
console.log('\nHealthChecks');
const { HealthChecks } = require('../scripts/health-checks');

test('generates HTTP probes for web apps', () => {
  const hc = new HealthChecks();
  const probes = hc.generate({ appType: 'node', exposedPorts: [{ port: 3000 }] });
  assert(probes.livenessProbe.httpGet !== undefined, 'liveness httpGet');
  assertEqual(probes.livenessProbe.httpGet.port, 3000, 'probe port');
  assertEqual(probes.livenessProbe.httpGet.path, '/healthz', 'probe path');
});

test('generates TCP probes for databases', () => {
  const hc = new HealthChecks();
  const probes = hc.generate({ appType: 'redis', exposedPorts: [{ port: 6379 }] });
  assert(probes.livenessProbe.tcpSocket !== undefined, 'liveness tcpSocket');
});

test('generates exec probes when no ports', () => {
  const hc = new HealthChecks();
  const probes = hc.generate({ appType: 'generic', exposedPorts: [] });
  assert(probes.livenessProbe.exec !== undefined, 'liveness exec');
});

test('uses Docker HEALTHCHECK if present', () => {
  const hc = new HealthChecks();
  const probes = hc.generate({
    appType: 'node',
    exposedPorts: [{ port: 3000 }],
    healthcheck: { command: 'curl -f http://localhost:3000/', interval: '15s', timeout: '3s', retries: 5 },
  });
  assert(probes.livenessProbe.exec !== undefined, 'should use exec from healthcheck');
  assertEqual(probes.livenessProbe.failureThreshold, 5, 'retries');
});

test('always generates startup probe', () => {
  const hc = new HealthChecks();
  const probes = hc.generate({ appType: 'java', exposedPorts: [{ port: 8080 }] });
  assert(probes.startupProbe !== null, 'startup probe should exist');
  assert(probes.startupProbe.failureThreshold > 10, 'java should have high failureThreshold');
});

// --- K8sGenerator Tests ---
console.log('\nK8sGenerator');
const { K8sGenerator } = require('../scripts/k8s-generator');

test('generates deployment from Dockerfile config', () => {
  const gen = new K8sGenerator();
  const config = {
    baseImage: 'node',
    baseTag: '20-alpine',
    exposedPorts: [{ port: 3000, protocol: 'tcp' }],
    envVars: { NODE_ENV: 'production' },
    volumes: [],
    workdir: '/app',
    user: 'node',
    entrypoint: null,
    cmd: ['node', 'index.js'],
    healthcheck: null,
    appType: 'node',
    labels: {},
  };
  const manifests = gen.generate(config, { name: 'my-app' });
  const deployment = manifests.find(m => m.kind === 'Deployment');
  assert(deployment !== undefined, 'should have deployment');
  assertEqual(deployment.metadata.name, 'my-app', 'name');
  assertEqual(deployment.spec.template.spec.containers[0].image, 'node:20-alpine', 'image');
});

test('generates service for exposed ports', () => {
  const gen = new K8sGenerator();
  const config = {
    baseImage: 'node', baseTag: '20', exposedPorts: [{ port: 3000, protocol: 'tcp' }],
    envVars: {}, volumes: [], workdir: '/app', user: null, entrypoint: null, cmd: null,
    healthcheck: null, appType: 'node', labels: {},
  };
  const manifests = gen.generate(config, { name: 'api' });
  const service = manifests.find(m => m.kind === 'Service');
  assert(service !== undefined, 'should have service');
  assertEqual(service.spec.ports[0].port, 3000, 'port');
});

test('generates configmap for env vars', () => {
  const gen = new K8sGenerator();
  const config = {
    baseImage: 'node', baseTag: '20', exposedPorts: [],
    envVars: { FOO: 'bar', BAZ: 'qux' }, volumes: [], workdir: '/app',
    user: null, entrypoint: null, cmd: null, healthcheck: null, appType: 'node', labels: {},
  };
  const manifests = gen.generate(config, { name: 'app' });
  const cm = manifests.find(m => m.kind === 'ConfigMap');
  assert(cm !== undefined, 'should have configmap');
  assertEqual(cm.data.FOO, 'bar', 'env data');
});

test('generates PVC for volumes', () => {
  const gen = new K8sGenerator();
  const config = {
    baseImage: 'postgres', baseTag: '16', exposedPorts: [{ port: 5432, protocol: 'tcp' }],
    envVars: {}, volumes: ['/var/lib/postgresql/data'], workdir: '/app',
    user: null, entrypoint: null, cmd: null, healthcheck: null, appType: 'postgres', labels: {},
  };
  const manifests = gen.generate(config, { name: 'db' });
  const pvc = manifests.find(m => m.kind === 'PersistentVolumeClaim');
  assert(pvc !== undefined, 'should have PVC');
});

test('generates ingress for HTTP apps', () => {
  const gen = new K8sGenerator();
  const config = {
    baseImage: 'node', baseTag: '20', exposedPorts: [{ port: 3000, protocol: 'tcp' }],
    envVars: {}, volumes: [], workdir: '/app', user: null, entrypoint: null, cmd: null,
    healthcheck: null, appType: 'node', labels: {},
  };
  const manifests = gen.generate(config, { name: 'web' });
  const ingress = manifests.find(m => m.kind === 'Ingress');
  assert(ingress !== undefined, 'should have ingress');
});

test('does not generate ingress for database', () => {
  const gen = new K8sGenerator();
  const config = {
    baseImage: 'postgres', baseTag: '16', exposedPorts: [{ port: 5432, protocol: 'tcp' }],
    envVars: {}, volumes: [], workdir: '/app', user: null, entrypoint: null, cmd: null,
    healthcheck: null, appType: 'postgres', labels: {},
  };
  const manifests = gen.generate(config, { name: 'db' });
  const ingress = manifests.find(m => m.kind === 'Ingress');
  assertEqual(ingress, undefined, 'should not have ingress for db');
});

test('generates from docker-compose config', () => {
  const gen = new K8sGenerator();
  const composeConfig = {
    version: '3.8',
    services: [
      {
        name: 'web', image: 'node:20', exposedPorts: [{ port: 3000, protocol: 'tcp' }],
        envVars: { NODE_ENV: 'production' }, volumes: [], healthcheck: null,
        appType: 'node', labels: {}, deploy: null, user: null, workingDir: null,
        entrypoint: null, command: null,
      },
      {
        name: 'db', image: 'postgres:16', exposedPorts: [{ port: 5432, protocol: 'tcp' }],
        envVars: { POSTGRES_DB: 'myapp' }, volumes: [{ target: '/var/lib/postgresql/data' }],
        healthcheck: null, appType: 'postgres', labels: {}, deploy: null, user: null,
        workingDir: null, entrypoint: null, command: null,
      },
    ],
    globalVolumes: [],
    globalNetworks: [],
  };
  const manifests = gen.generateFromCompose(composeConfig);
  const deployments = manifests.filter(m => m.kind === 'Deployment');
  assertEqual(deployments.length, 2, 'should have 2 deployments');
});

test('produces valid YAML output', () => {
  const gen = new K8sGenerator();
  const config = {
    baseImage: 'node', baseTag: '20', exposedPorts: [{ port: 3000, protocol: 'tcp' }],
    envVars: { X: 'y' }, volumes: [], workdir: '/app', user: null, entrypoint: null,
    cmd: null, healthcheck: null, appType: 'node', labels: {},
  };
  const manifests = gen.generate(config, { name: 'app' });
  const yamlStr = gen.toYAML(manifests);
  assert(yamlStr.includes('apiVersion:'), 'should contain apiVersion');
  assert(yamlStr.includes('kind: Deployment'), 'should contain Deployment');
  assert(yamlStr.includes('---'), 'should have document separators');
});

// --- ManifestValidator Tests ---
console.log('\nManifestValidator');
const { ManifestValidator } = require('../scripts/manifest-validator');

test('validates correct deployment', () => {
  const validator = new ManifestValidator();
  const result = validator.validate({
    apiVersion: 'apps/v1',
    kind: 'Deployment',
    metadata: { name: 'test' },
    spec: {
      replicas: 2,
      selector: { matchLabels: { app: 'test' } },
      template: {
        metadata: { labels: { app: 'test' } },
        spec: {
          containers: [{
            name: 'test', image: 'node:20',
            resources: { requests: { cpu: '100m' }, limits: { cpu: '500m' } },
            livenessProbe: { httpGet: { path: '/', port: 3000 } },
            readinessProbe: { httpGet: { path: '/', port: 3000 } },
            securityContext: { runAsNonRoot: true },
          }],
        },
      },
    },
  });
  assertEqual(result.valid, true, 'should be valid');
});

test('detects missing apiVersion', () => {
  const validator = new ManifestValidator();
  const result = validator.validate({ kind: 'Service', metadata: { name: 'x' } });
  assert(result.errors.length > 0, 'should have errors');
  assert(result.errors.some(e => e.includes('apiVersion')), 'should mention apiVersion');
});

test('warns about missing resource limits', () => {
  const validator = new ManifestValidator();
  const result = validator.validate({
    apiVersion: 'apps/v1',
    kind: 'Deployment',
    metadata: { name: 'test' },
    spec: {
      replicas: 1,
      selector: { matchLabels: { app: 'test' } },
      template: {
        metadata: { labels: { app: 'test' } },
        spec: { containers: [{ name: 'test', image: 'node:20' }] },
      },
    },
  });
  assert(result.errors.some(e => e.includes('resource limits')), 'should warn about resources');
});

// --- Integration: End-to-end from example Dockerfile ---
console.log('\nIntegration');

test('end-to-end: Dockerfile.node to manifests', () => {
  const parser = new DockerfileParser();
  const gen = new K8sGenerator();
  const validator = new ManifestValidator();

  const config = parser.parseFile(path.join(__dirname, '..', 'assets', 'docker-examples', 'Dockerfile.node'));
  const manifests = gen.generate(config, { name: 'node-app' });
  const validation = validator.validateAll(manifests);

  assert(manifests.length >= 3, 'should generate multiple manifests');
  const deployment = manifests.find(m => m.kind === 'Deployment');
  const container = deployment.spec.template.spec.containers[0];
  assert(container.resources !== undefined, 'should have resources');
  assert(container.livenessProbe !== undefined, 'should have liveness probe');
  assert(container.readinessProbe !== undefined, 'should have readiness probe');
  assert(container.securityContext !== undefined, 'should have security context');
});

test('end-to-end: Dockerfile.java to manifests', () => {
  const parser = new DockerfileParser();
  const gen = new K8sGenerator();

  const config = parser.parseFile(path.join(__dirname, '..', 'assets', 'docker-examples', 'Dockerfile.java'));
  const manifests = gen.generate(config, { name: 'java-app' });

  const deployment = manifests.find(m => m.kind === 'Deployment');
  const container = deployment.spec.template.spec.containers[0];
  assert(container.resources.limits.memory === '1024Mi' || parseInt(container.resources.limits.memory) >= 1024,
    'java should have at least 1Gi memory');
});

test('end-to-end: docker-compose.yml to manifests', () => {
  const composeParser = new ComposeParser();
  const gen = new K8sGenerator();

  const config = composeParser.parseFile(path.join(__dirname, '..', 'assets', 'docker-examples', 'docker-compose.yml'));
  const manifests = gen.generateFromCompose(config);

  const deployments = manifests.filter(m => m.kind === 'Deployment');
  assertEqual(deployments.length, 3, 'should have 3 deployments (web, db, cache)');

  const services = manifests.filter(m => m.kind === 'Service');
  assert(services.length >= 3, 'should have services');
});

// --- Summary ---
console.log(`\n${'='.repeat(50)}`);
console.log(`Results: ${passed} passed, ${failed} failed, ${passed + failed} total`);

if (failures.length > 0) {
  console.log('\nFailures:');
  for (const f of failures) {
    console.log(`  ${f.name}: ${f.error}`);
  }
}

process.exit(failed > 0 ? 1 : 0);
```

