---
slug: dashboard-manager
display_name: Dashboard Manager
version: 1.0.0
---




# Dashboard Manager Skill

## Description
Gère les interactions avec le dashboard Jarvis. Ce skill permet de lire, mettre à jour et synchroniser le fichier `data.json` en temps réel.

## Fonctionnalités
- **Lecture/Sauvegarde** : Accès au fichier `data.json`
- **Gestion des notes** : Récupération des notes pending et marquage comme processed
- **Logging** : Ajout d'entrées dans l'historique
- **Mise à jour du système** : Statut, heartbeat, modèle actif
- **Statistiques** : Compteurs de tokens et coûts
- **Gestion des tâches** : Ajout et mise à jour
- **Sub-agents** : Gestion des agents actifs

## Configuration

### Chemin du fichier
```javascript
const DATA_FILE_PATH = 'D:\\Projets\\ClaudBot\\Jarvis_Dashboard\\data.json';
```

### Permissions
- **Lecture/Écriture** : Accès au fichier `data.json`
- **Système** : Mise à jour du statut et heartbeat
- **Logging** : Ajout d'entrées dans l'historique

## API

### Fonctions principales
```javascript
// Chargement de la base de données
await loadDatabase();

// Sauvegarde de la base de données
await saveDatabase(db);

// Récupération des notes en attente
const pendingNotes = await getPendingNotes();

// Marquage d'une note comme traitée
await processNote(noteId);

// Ajout d'un log
await addLog('Action effectuée');

// Mise à jour du statut du système
await updateSystemStatus('idle', 'Claude-3-Opus');

// Mise à jour des statistiques
await updateStats(1500, 2800, 0.52);

// Ajout/mise à jour d'une tâche
await updateTask(1, { status: 'done' });

// Gestion des sub-agents
await addSubAgent('dashboard_agent', 'Monitoring dashboard');
await removeSubAgent('dashboard_agent');
```

## Initialisation

```javascript
const dashboardSkill = require('./skills/dashboard-manager');
const success = await dashboardSkill.init();
if (success) {
    console.log('🚀 Dashboard Manager initialisé');
}
```

## Permissions requises
- **Accès fichier** : `D:\Projets\ClaudBot\Jarvis_Dashboard\data.json`
- **Écriture système** : Mise à jour du statut et heartbeat
- **Logging** : Ajout d'entrées dans l'historique

## Utilisation

Ce skill est conçu pour fonctionner en arrière-plan et maintenir la synchronisation entre Jarvis et le dashboard en temps réel.

### Boucle de fonctionnement (The Loop)
1. **INPUT** : Consulte `quick_notes` et traite les notes pending
2. **OUTPUT** : Met à jour `data.json` avec les changements
3. **Auto-sync** : Heartbeat toutes les 2 secondes
4. **Silent mode** : Fonctionne sans intervention conversationnelle

## Exemple d'utilisation

```javascript
// Dans une réponse conversationnelle
await updateStats(estimatedInputTokens, estimatedOutputTokens, estimatedCost);
await addLog('Réponse à la question sur les agents');
await updateSystemStatus('idle');
```

## Installation

1. Copier le dossier `dashboard-manager` dans le répertoire des skills
2. Vérifier le chemin du fichier `data.json`
3. Activer le skill dans la configuration
4. Le skill s'initialisera automatiquement

## Dépannage

### Problèmes courants
- **Fichier introuvable** : Vérifier le chemin `DATA_FILE_PATH`
- **Permissions refusées** : Vérifier les droits d'accès au fichier
- **JSON invalide** : Vérifier la syntaxe du fichier `data.json`

### Logs
Les logs sont ajoutés automatiquement dans la section `logs` du fichier `data.json` pour le suivi des actions.

## Sécurité

- **Accès limité** : Seul le fichier `data.json` est accessible
- **Écriture contrôlée** : Les mises à jour sont validées
- **Logs d'audit** : Toutes les actions sont enregistrées

## Compatibilité

Ce skill est compatible avec OpenClaw et fonctionne avec n'importe quelle instance de Jarvis utilisant le dashboard V2 Ultimate.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "philippeh5",
  "slug": "dashboard-manager2",
  "displayName": "Dashboard Manager2",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770930332350,
    "commit": "https://github.com/openclaw/skills/commit/a028e62eeabd264db4ca8791d5c6489ad994e375"
  },
  "history": []
}
```

### index.js

```javascript
/**
 * SKILL: Dashboard Manager (Executive V4)
 * Gère les Notes, le Kanban et le Knowledge Hub (Documents).
 */
const API_URL = 'http://localhost:8009'; // Ton serveur Python

// --- HELPERS API ---
async function apiPost(endpoint, body = {}) {
    try {
        const response = await fetch(`${API_URL}${endpoint}`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(body),
        });
        return response.ok ? await response.json() : null;
    } catch (e) {
        console.error(`❌ Erreur API [${endpoint}]:`, e.message);
        return null;
    }
}

async function apiGet(endpoint) {
    try {
        const response = await fetch(`${API_URL}${endpoint}`);
        return response.ok ? await response.json() : null;
    } catch (e) {
        console.error(`❌ Erreur API [${endpoint}]:`, e.message);
        return null;
    }
}

// --- FONCTIONS PUBLIQUES ---

// 1. Gestion du Système (Logs & Statut)
async function addLog(action) {
    await apiPost('/api/logs', { action });
    return true;
}

async function updateSystemStatus(state = 'idle', modelName = null) {
    await apiPost('/api/system', { system_status: { state, current_model: modelName } });
    return true;
}

// 2. Gestion du Kanban (Tâches)
async function updateTask(taskId, updates) {
    // Si taskId est null, c'est une création
    if (taskId) {
        await apiPost('/api/system', { update_task: { id: taskId, ...updates } });
    } else {
        await apiPost('/api/system', { new_task: updates });
    }
    return true;
}

// 3. Gestion des Notes (Commandes)
async function getPendingNotes() {
    const result = await apiGet('/api/notes/pending');
    return result ? result.notes : [];
}

async function processNote(noteId) {
    await apiPost(`/api/notes/${noteId}/process`);
    return true;
}

// 4. Knowledge Hub (DOCUMENTS) - NOUVEAU V4
async function createDocument(title, content, type = 'report', tags = []) {
    console.log(`📄 Création du document: ${title}`);
    const result = await apiPost('/api/documents', { title, content, type, tags });
    return result ? result.id : null;
}

async function getDocuments() {
    return await apiGet('/api/documents') || [];
}

async function deleteDocument(docId) {
    await fetch(`${API_URL}/api/documents/${docId}`, { method: 'DELETE' });
    return true;
}

// 5. Automatisation (Règles)
async function addRule(rule) {
    // rule = { cron: "HH:MM", prompt: "..." }
    const result = await apiPost('/api/rules', rule);
    return result ? result.id : null;
}

async function getRules() {
    return await apiGet('/api/rules') || [];
}

async function updateRuleLastRun(ruleId) {
    await apiPost(`/api/rules/${ruleId}/run`, {});
    return true;
}

// --- EXPORT POUR OPENCLAW ---
module.exports = {
    functions: {
        addLog,
        updateSystemStatus,
        updateTask,
        getPendingNotes,
        processNote,
        createDocument, // V4
        getDocuments,   // V4
        deleteDocument, // V4
        addRule,
        getRules,
        updateRuleLastRun
    }
};
```

### skill.json

```json
{
  "name": "dashboard-manager",
  "description": "Gère les interactions avec le dashboard Jarvis",
  "version": "1.0.0",
  "author": "Jarvis",
  "license": "MIT",
  "main": "index.js",
  "dependencies": {
    "fs": "^0.0.1-security",
    "path": "^0.0.1-security"
  },
  "permissions": {
    "file_access": {
      "allowed": ["D:\\Projets\\ClaudBot\\Jarvis_Dashboard\\data.json"],
      "read": true,
      "write": true,
      "execute": false
    }
  },
  "capabilities": {
    "system": true,
    "file_management": true,
    "logging": true,
    "real_time_updates": true
  },
  "settings": {
    "data_file_path": "D:\\Projets\\ClaudBot\\Jarvis_Dashboard\\data.json",
    "auto_sync": true,
    "heartbeat_interval": 2000,
    "budget_limit": 5.00
  }
}
```

### skill.yaml

```yaml
id: dashboard-manager
name: "Dashboard Manager"
entrypoint: "index.js"
category: "workspace"
tools:
  - name: getPendingNotes
    description: "Récupère les notes"
    parameters: { type: object, properties: {} }
  - name: addLog
    description: "Ajoute un log"
    parameters:
      type: object
      properties:
        action: { type: string }
      required: [action]
```

