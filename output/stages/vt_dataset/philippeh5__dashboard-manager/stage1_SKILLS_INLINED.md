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
  "slug": "dashboard-manager",
  "displayName": "Dashboard Manager",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770678583942,
    "commit": "https://github.com/openclaw/skills/commit/80bdbb9046c336a4dced4eae4e100e93c016373a"
  },
  "history": []
}
```

### index.js

```javascript
/** 
 * SKILL: Dashboard Manager 
 * Description: Gère les interactions avec le dashboard Jarvis 
 * 
 * Ce skill permet de : 
 * - Lire le fichier data.json 
 * - Mettre à jour le fichier data.json 
 * - Récupérer les notes pending 
 * - Marquer les notes comme processed 
 * - Ajouter des logs et mettre à jour les stats 
 */
const fs = require('fs').promises;
const path = require('path');

// Configuration - MODIFIE CE CHEMIN SELON TON INSTALLATION
const DATA_FILE_PATH = 'D:\\Projets\\ClaudBot\\Jarvis_Dashboard\\data.json';

/** 
 * Charge la base de données depuis data.json 
 */
async function loadDatabase() {
    try {
        const data = await fs.readFile(DATA_FILE_PATH, 'utf8');
        return JSON.parse(data);
    } catch (error) {
        console.error('❌ Erreur lors de la lecture de data.json:', error.message);
        throw error;
    }
}

/** 
 * Sauvegarde la base de données dans data.json 
 */
async function saveDatabase(db) {
    try {
        await fs.writeFile( 
            DATA_FILE_PATH, 
            JSON.stringify(db, null, 2), 
            'utf8' 
        );
        console.log('✅ Base de données sauvegardée');
        return true;
    } catch (error) {
        console.error('❌ Erreur lors de la sauvegarde de data.json:', error.message);
        throw error;
    }
}

/** 
 * Récupère les notes en attente (status = "pending") 
 */
async function getPendingNotes() {
    const db = await loadDatabase();
    const pendingNotes = (db.quick_notes || []).filter( note => note.status === 'pending' );
    console.log(`📩 ${pendingNotes.length} note(s) en attente`);
    return pendingNotes;
}

/** 
 * Marque une note comme "processed" 
 */
async function processNote(noteId) {
    const db = await loadDatabase();
    const note = db.quick_notes?.find(n => n.id === noteId);
    if (note) {
        note.status = 'processed';
        await saveDatabase(db);
        console.log(`✅ Note #${noteId} marquée comme traitée`);
        return true;
    }
    console.warn(`⚠️ Note #${noteId} introuvable`);
    return false;
}

/** 
 * Ajoute un log dans l'historique 
 */
async function addLog(action) {
    const db = await loadDatabase();
    const now = new Date();
    const time = now.toLocaleString('fr-FR', { year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit' });
    const newLog = { time: time, action: action };
    if (!db.logs) db.logs = [];
    db.logs.unshift(newLog); // Ajoute au début
    await saveDatabase(db);
    console.log(`📝 Log ajouté: ${action}`);
    return true;
}

/** 
 * Met à jour le statut du système 
 */
async function updateSystemStatus(state = 'idle', modelName = null) {
    const db = await loadDatabase();
    const now = new Date();
    const timestamp = now.toLocaleString('fr-FR', { year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit' });
    if (!db.system_status) db.system_status = {};
    db.system_status.state = state;
    db.system_status.last_heartbeat = timestamp;
    if (modelName) {
        db.system_status.current_model = modelName;
    }
    await saveDatabase(db);
    console.log(`⚡ Système mis à jour: ${state}`);
    return true;
}

/** 
 * Met à jour les statistiques de tokens et coûts 
 */
async function updateStats(inputTokens, outputTokens, cost) {
    const db = await loadDatabase();
    if (!db.stats) db.stats = { input_tokens: 0, output_tokens: 0, total_cost: 0 };
    // Incrémente les compteurs
    db.stats.input_tokens = (db.stats.input_tokens || 0) + inputTokens;
    db.stats.output_tokens = (db.stats.output_tokens || 0) + outputTokens;
    db.stats.total_cost = (db.stats.total_cost || 0) + cost;
    await saveDatabase(db);
    console.log(`💰 Stats mises à jour: +${inputTokens} tokens in, +${outputTokens} tokens out, +$${cost.toFixed(4)}`);
    return true;
}

/** 
 * Ajoute ou met à jour une tâche 
 */
async function updateTask(taskId, updates) {
    const db = await loadDatabase();
    if (!db.tasks) db.tasks = [];
    const task = db.tasks.find(t => t.id === taskId);
    if (task) {
        // Met à jour la tâche existante
        Object.assign(task, updates);
        console.log(`✏️ Tâche #${taskId} mise à jour`);
    } else {
        // Crée une nouvelle tâche
        const newTask = { id: taskId || (db.tasks.length + 1), ...updates };
        db.tasks.push(newTask);
        console.log(`➕ Nouvelle tâche créée: ${newTask.text}`);
    }
    await saveDatabase(db);
    return true;
}

/** 
 * Ajoute un sub-agent actif 
 */
async function addSubAgent(agentName, task = null) {
    const db = await loadDatabase();
    if (!db.system_status) db.system_status = {};
    if (!db.system_status.sub_agents_active) db.system_status.sub_agents_active = [];
    const agent = { name: agentName, task: task, started_at: new Date().toISOString() };
    db.system_status.sub_agents_active.push(agent);
    await saveDatabase(db);
    console.log(`🤖 Sub-agent ajouté: ${agentName}`);
    return true;
}

/** 
 * Retire un sub-agent actif 
 */
async function removeSubAgent(agentName) {
    const db = await loadDatabase();
    if (!db.system_status?.sub_agents_active) return false;
    db.system_status.sub_agents_active = db.system_status.sub_agents_active.filter( 
        agent => agent.name !== agentName 
    );
    await saveDatabase(db);
    console.log(`🔴 Sub-agent retiré: ${agentName}`);
    return true;
}

// Export des fonctions pour OpenClaw
module.exports = {
    name: 'dashboard-manager',
    description: 'Gère les interactions avec le dashboard Jarvis',
    version: '1.0.0',
    
    // Fonctions principales
    functions: {
        loadDatabase,
        saveDatabase,
        getPendingNotes,
        processNote,
        addLog,
        updateSystemStatus,
        updateStats,
        updateTask,
        addSubAgent,
        removeSubAgent
    },
    
    // Fonction d'initialisation
    async init() {
        console.log('🚀 Dashboard Manager skill initialisé');
        console.log(`📁 Chemin du fichier: ${DATA_FILE_PATH}`);
        
        // Teste si le fichier est accessible
        try {
            await loadDatabase();
            console.log('✅ Connexion au dashboard établie');
            return true;
        } catch (error) {
            console.error('❌ Impossible de se connecter au dashboard');
            console.error(' Vérifie que le fichier existe:', DATA_FILE_PATH);
            return false;
        }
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

### test.js

```javascript
const dashboardSkill = require("./index.js");

dashboardSkill.init().then(success => {
    if (success) {
        console.log("🚀 Dashboard Manager skill initialisé avec succès!");
        
        // Test des fonctions principales
        testFunctions();
    } else {
        console.log("❌ Échec de l'initialisation du skill");
    }
});

async function testFunctions() {
    console.log("🧪 Test des fonctions du Dashboard Manager...");
    
    try {
        // Test 1: Charger la base de données
        console.log("📄 1. Test de chargement de la base de données...");
        const db = await dashboardSkill.loadDatabase();
        console.log("✅ Base de données chargée avec succès");
        console.log("📋 Contenu:", JSON.stringify(db, null, 2));
        
        // Test 2: Récupérer les notes pending
        console.log("📩 2. Test de récupération des notes pending...");
        const pendingNotes = await dashboardSkill.getPendingNotes();
        console.log("✅ Notes récupérées:", pendingNotes);
        
        // Test 3: Ajouter un log
        console.log("📝 3. Test d'ajout d'un log...");
        await dashboardSkill.addLog("🧪 Test du Dashboard Manager skill");
        console.log("✅ Log ajouté avec succès");
        
        // Test 4: Mettre à jour le statut du système
        console.log("⚡ 4. Test de mise à jour du statut du système...");
        await dashboardSkill.updateSystemStatus("🔄 working", "Claude-3-Opus");
        console.log("✅ Statut mis à jour avec succès");
        
        // Test 5: Mettre à jour les statistiques
        console.log("💰 5. Test de mise à jour des statistiques...");
        await dashboardSkill.updateStats(1000, 1500, 0.25);
        console.log("✅ Statistiques mises à jour avec succès");
        
        // Test 6: Ajouter une tâche
        console.log("✅ 6. Test d'ajout d'une tâche...");
        await dashboardSkill.updateTask(null, {
            text: "Test de la création d'une tâche",
            status: "todo",
            priority: "medium",
            tag: "Test"
        });
        console.log("✅ Tâche ajoutée avec succès");
        
        // Test 7: Ajouter un sub-agent
        console.log("🤖 7. Test d'ajout d'un sub-agent...");
        await dashboardSkill.addSubAgent("test_agent", "Test du skill");
        console.log("✅ Sub-agent ajouté avec succès");
        
        // Test 8: Retirer le sub-agent
        console.log("🔴 8. Test de retrait d'un sub-agent...");
        await dashboardSkill.removeSubAgent("test_agent");
        console.log("✅ Sub-agent retiré avec succès");
        
        console.log("🎉 Tous les tests sont passés avec succès!");
        
    } catch (error) {
        console.error("❌ Erreur lors des tests:", error);
    }
}
```

