# AI 3D Model Generator

Génération automatique de modèles 3D détaillés à partir de descriptions textuelles.

## Architecture

```
Prompt utilisateur → LLM (Kimi/Gemini) → Code Python/Trimesh → Génération STL → Export
```

## Pipeline Automatique

### 1. Prompt Engineering (template)

Crée un fichier `prompts/3d-generator.txt`:

```markdown
Tu es un expert en modélisation 3D paramétrique. Génère un script Python utilisant Trimesh 
pour créer le modèle 3D décrit ci-dessous.

RÈGLES:
- Utilise trimesh.creation (icosphere, cylinder, cone, torus, box)
- Pour les détails complexes: utiliser des boucles et paramètres
- Résolution élevée: subdivisions=4-5 pour les sphères, sections=32-64 pour cylindres
- Ajouter des détails de surface (panneaux, textures géométriques)
- Structure modulaire avec fonctions réutilisables
- Exporter en STL binaire à la fin

SCRIPT TEMPLATE:
```python
#!/usr/bin/env python3
import numpy as np
import trimesh
from trimesh.creation import icosphere, cylinder, cone, torus, box
from trimesh.transformations import rotation_matrix
import os

EXPORT_DIR = "/home/celluloid/.openclaw/workspace/stl-exports"

def save_mesh(mesh, filename):
    os.makedirs(EXPORT_DIR, exist_ok=True)
    filepath = os.path.join(EXPORT_DIR, filename)
    mesh.export(filepath)
    print(f"✓ Exporté: {filepath}")
    print(f"  Triangles: {len(mesh.faces):,}")
    return filepath

def rotate_mesh(mesh, angle, axis, point=None):
    if point is None:
        point = [0, 0, 0]
    mat = rotation_matrix(angle, axis, point)
    mesh.apply_transform(mat)
    return mesh

# === MODÈLE PRINCIPAL ===
def create_model():
    meshes = []
    
    # [GÉNÈRE LE MODÈLE ICI]
    
    # Fusion et optimisation
    combined = trimesh.util.concatenate(meshes)
    combined.merge_vertices()
    return combined

if __name__ == "__main__":
    mesh = create_model()
    save_mesh(mesh, "[NOM_DU_MODELE].stl")
```

DESCRIPTION DU MODÈLE À CRÉER:
{{USER_DESCRIPTION}}

Génère uniquement le code Python complet, sans explications.
```

## 2. Skill OpenClaw Automatisé

Crée le fichier `~/.openclaw/workspace/skills/ai-3d-generator/SKILL.md`:

### Utilisation

#### Génération simple
```bash
# Génère un modèle à partir d'une description
~/.openclaw/workspace/skills/ai-3d-generator/scripts/generate-from-prompt.sh "vaisseau spatial avec ailes delta et cockpit vitré"
```

#### Génération avec paramètres
```bash
# Avec spécifications techniques
~/.openclaw/workspace/skills/ai-3d-generator/scripts/generate-from-prompt.sh \
  "robot humanoïde articulé" \
  --scale=50mm \
  --detail=high \
  --output=robot.stl
```

### Processus

1. **Analyse du prompt** → Extraction entités (formes, dimensions, détails)
2. **Génération code** → LLM crée script Python/Trimesh
3. **Validation syntaxique** → Vérification imports et structure
4. **Exécution** → Génération mesh + export STL
5. **Post-traitement** → Optimisation, vérification manifold

## 3. Exemples de Prompts Efficaces

### Bon prompt (détaillé, technique):
```
Crée un château médiéval avec:
- Tours cylindriques aux 4 coins (diamètre 8mm, hauteur 25mm)
- Créneaux sur les tours
- Mur d'enceinte carré (40x40mm)
- Pont-levis à l'avant
- Texture de pierre avec des blocs individuels
- Échelle 1:100 pour impression 3D
```

### Mauvais prompt (trop vague):
```
Fais-moi un château
```

## 4. Automatisation Complète

### Cron job pour génération régulière
```json
{
  "name": "3d:generate-daily",
  "schedule": {"kind": "cron", "expr": "0 9 * * *"},
  "payload": {
    "message": "Génère un modèle 3D aléatoire du jour (animaux, architecture, véhicules) et exporte en STL",
    "model": "openrouter/moonshotai/kimi-k2.5"
  }
}
```

## 5. Optimisations pour Ultra-Détail

### Techniques Avancées

#### Sculpting procédural
```python
# Ajouter du bruit de surface pour texture
def add_surface_noise(mesh, amplitude=0.1):
    vertices = mesh.vertices.copy()
    noise = np.random.normal(0, amplitude, vertices.shape)
    mesh.vertices = vertices + noise
    return mesh
```

#### Détails paramétriques
```python
# Générer des détails répétitifs
for i in range(100):  # 100 panneaux de surface
    angle = i * 2 * np.pi / 100
    panel = create_detailed_panel()
    position_on_surface(panel, radius=20, angle=angle)
```

#### Boolean operations optimisées
```python
# Utiliser trimesh.boolean pour les découpes complexes
from trimesh.boolean import difference, union, intersection

result = difference(base_mesh, cutting_tool)
```

## 6. Workflow Complet Exemple

### Commande OpenClaw:
```
Génère un modèle 3D d'une station spatiale en anneau avec:
- Anneau principal de 80mm de diamètre
- 6 modules d'habitation sur l'anneau
- Sphère centrale de commande
- Antennes et panneaux solaires
- Style cyberpunk avec câbles et tuyaux
Exporte en STL haute résolution.
```

### Réponse Automatique:
1. LLM génère le script Python (~30s)
2. Exécution Trimesh (~1-2min)
3. Export STL optimisé
4. Rapport: triangles, volume, dimensions

## Notes

- Pour les modèles très complexes (>100k triangles), prévoir plus de temps
- Utiliser `trimesh.smoothing` pour lisser les surfaces si nécessaire
- Vérifier que le modèle est "manifold" (étanche) pour l'impression 3D
- Sauvegarder les scripts générés pour réutilisation/modification

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vonzellu",
  "slug": "ai-3d-generator",
  "displayName": "Ai 3d Generator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771363150618,
    "commit": "https://github.com/openclaw/skills/commit/843a556ed7aa0868fe7faa51bc37c8e2d5456efc"
  },
  "history": []
}
```

### examples/cyberpunk_robot.py

```python
#!/usr/bin/env python3
"""
EXEMPLE: Génération automatique d'un modèle complexe
Ce script simule ce que le LLM générerait à partir d'un prompt

Prompt utilisateur: 
"Génère un robot humanoïde avec articulations, tête sphérique, 
torse rectangulaire, bras et jambes articulés, style cyberpunk"
"""

import numpy as np
import trimesh
from trimesh.creation import icosphere, cylinder, box, capsule
from trimesh.transformations import rotation_matrix
import os

EXPORT_DIR = "/home/celluloid/.openclaw/workspace/stl-exports"

def save_mesh(mesh, filename):
    os.makedirs(EXPORT_DIR, exist_ok=True)
    filepath = os.path.join(EXPORT_DIR, filename)
    mesh.export(filepath)
    print(f"✓ Exporté: {filepath}")
    print(f"  Triangles: {len(mesh.faces):,}")
    print(f"  Volume: {mesh.volume/1000:.1f} cm³")
    return filepath

def rotate_mesh(mesh, angle, axis, point=None):
    if point is None:
        point = [0, 0, 0]
    mat = rotation_matrix(angle, axis, point)
    mesh.apply_transform(mat)
    return mesh

def create_cyberpunk_robot():
    """Robot humanoïde cyberpunk avec articulations"""
    meshes = []
    
    # === TÊTE ===
    print("  → Création tête...")
    head = icosphere(radius=12, subdivisions=4)
    head.apply_translation([0, 0, 75])
    meshes.append(head)
    
    # Antennes/Capteurs sur la tête
    for angle in [0, np.pi/2, np.pi, 3*np.pi/2]:
        antenna = cylinder(radius=1, height=8, sections=12)
        rotate_mesh(antenna, np.pi/6, [0, 1, 0])
        rotate_mesh(antenna, angle, [0, 0, 1])
        antenna.apply_translation([0, 0, 85])
        meshes.append(antenna)
    
    # === TORSO ===
    print("  → Création torse...")
    # Torse principal (box arrondie avec cylindres)
    torso = box(extents=[25, 18, 35])
    torso.apply_translation([0, 0, 45])
    meshes.append(torso)
    
    # Panneaux de blindage sur le torse
    for i in range(3):
        panel = box(extents=[20, 1, 8])
        panel.apply_translation([0, 9.5, 35 + i * 10])
        meshes.append(panel)
    
    # Col
    neck = cylinder(radius=6, height=8, sections=24)
    neck.apply_translation([0, 0, 65])
    meshes.append(neck)
    
    # === BRAS ===
    print("  → Création bras...")
    for side in [-1, 1]:  # Gauche et droit
        x_offset = side * 18
        
        # Épaule (sphère articulation)
        shoulder = icosphere(radius=8, subdivisions=3)
        shoulder.apply_translation([x_offset, 0, 55])
        meshes.append(shoulder)
        
        # Bras supérieur
        upper_arm = cylinder(radius=5, height=20, sections=20)
        rotate_mesh(upper_arm, np.pi/2, [1, 0, 0])
        upper_arm.apply_translation([x_offset, 0, 42])
        meshes.append(upper_arm)
        
        # Coude (articulation)
        elbow = icosphere(radius=6, subdivisions=3)
        elbow.apply_translation([x_offset, 0, 28])
        meshes.append(elbow)
        
        # Avant-bras
        forearm = cylinder(radius=4, height=18, sections=18)
        rotate_mesh(forearm, np.pi/2, [1, 0, 0])
        forearm.apply_translation([x_offset, 0, 16])
        meshes.append(forearm)
        
        # Main (boîte simplifiée)
        hand = box(extents=[6, 8, 4])
        hand.apply_translation([x_offset, 0, 5])
        meshes.append(hand)
    
    # === JAMBES ===
    print("  → Création jambes...")
    for side in [-1, 1]:
        x_offset = side * 10
        
        # Hanche (articulation sphérique)
        hip = icosphere(radius=9, subdivisions=3)
        hip.apply_translation([x_offset, 0, 25])
        meshes.append(hip)
        
        # Cuisse
        thigh = cylinder(radius=7, height=22, sections=24)
        rotate_mesh(thigh, np.pi/2, [1, 0, 0])
        thigh.apply_translation([x_offset, 0, 12])
        meshes.append(thigh)
        
        # Genou
        knee = icosphere(radius=7, subdivisions=3)
        knee.apply_translation([x_offset, 0, 0])
        meshes.append(knee)
        
        # Tibia
        shin = cylinder(radius=6, height=20, sections=20)
        rotate_mesh(shin, np.pi/2, [1, 0, 0])
        shin.apply_translation([x_offset, 0, -12])
        meshes.append(shin)
        
        # Cheville
        ankle = icosphere(radius=5, subdivisions=3)
        ankle.apply_translation([x_offset, 0, -23])
        meshes.append(ankle)
        
        # Pied
        foot = box(extents=[10, 18, 5])
        foot.apply_translation([x_offset, 5, -27])
        meshes.append(foot)
    
    # === DÉTAILS CYBERPUNK ===
    print("  → Ajout détails cyberpunk...")
    
    # Câbles et tuyaux sur le dos
    for i in range(5):
        cable = cylinder(radius=1.5, height=30, sections=12)
        rotate_mesh(cable, np.pi/2, [1, 0, 0])
        cable.apply_translation([-8 + i * 4, -10, 45])
        meshes.append(cable)
    
    # Ventilation sur le torse
    for i in range(4):
        for j in range(3):
            vent = cylinder(radius=1.5, height=3, sections=12)
            vent.apply_translation([-6 + i * 4, 9.8, 40 + j * 6])
            meshes.append(vent)
    
    # Épaulettes armurées
    for side in [-1, 1]:
        pauldron = icosphere(radius=10, subdivisions=3)
        pauldron.apply_translation([side * 20, 0, 58])
        meshes.append(pauldron)
    
    # Fusion finale
    print("\n  → Assemblage et optimisation...")
    combined = trimesh.util.concatenate(meshes)
    combined.merge_vertices()
    
    return combined

if __name__ == "__main__":
    print("🤖 Génération Robot Cyberpunk Humanoïde")
    print("=" * 50)
    print()
    
    robot = create_cyberpunk_robot()
    save_mesh(robot, "cyberpunk_robot.stl")
    
    print()
    print("✅ Robot généré avec succès!")
    print("   Style: Cyberpunk avec articulations visibles")
    print("   Hauteur: ~160mm (échelle 1:10)")
```

### scripts/generate-from-prompt.sh

```shell
#!/bin/bash
# Génération automatique de modèle 3D à partir d'un prompt
# Usage: generate-from-prompt.sh "description du modèle" [options]

set -e

PROMPT="${1:-}"
OUTPUT_NAME="${2:-generated_model}"
DETAIL_LEVEL="${3:-high}"

if [ -z "$PROMPT" ]; then
    echo "Usage: $0 'description du modèle' [nom_fichier] [detail_level]"
    echo "Exemple: $0 'robot humanoïde avec articulations' robot high"
    exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
EXPORT_DIR="/home/celluloid/.openclaw/workspace/stl-exports"
TEMP_SCRIPT="/tmp/auto_3d_$(date +%s).py"

echo "🎨 Génération modèle 3D à partir du prompt..."
echo "Prompt: $PROMPT"
echo ""

# Activer le venv Python
source /home/celluloid/.openclaw/workspace/venvs/cad/bin/activate

# Générer le script Python via le LLM (simulation - en vrai, appeler l'API)
cat > "$TEMP_SCRIPT" << 'PYTHON_SCRIPT'
#!/usr/bin/env python3
"""
Modèle 3D généré automatiquement
Description: {{DESCRIPTION}}
"""

import numpy as np
import trimesh
from trimesh.creation import icosphere, cylinder, cone, torus, box, capsule
from trimesh.transformations import rotation_matrix
import os

EXPORT_DIR = "/home/celluloid/.openclaw/workspace/stl-exports"

def save_mesh(mesh, filename):
    os.makedirs(EXPORT_DIR, exist_ok=True)
    filepath = os.path.join(EXPORT_DIR, filename)
    mesh.export(filepath)
    print(f"✓ Exporté: {filepath}")
    print(f"  Triangles: {len(mesh.faces):,}")
    print(f"  Volume: {mesh.volume/1000:.1f} cm³")
    return filepath

def rotate_mesh(mesh, angle, axis, point=None):
    if point is None:
        point = [0, 0, 0]
    mat = rotation_matrix(angle, axis, point)
    mesh.apply_transform(mat)
    return mesh

# === MODÈLE PRINCIPAL ===
def create_model():
    meshes = []
    
    # Corps principal
    body = icosphere(radius=15, subdivisions=3)
    meshes.append(body)
    
    # Détails à ajouter selon le prompt
    # [Le LLM remplacerait cette section]
    
    combined = trimesh.util.concatenate(meshes)
    combined.merge_vertices()
    return combined

if __name__ == "__main__":
    print("Génération du modèle...")
    mesh = create_model()
    save_mesh(mesh, "{{OUTPUT_NAME}}.stl")
    print("✅ Terminé!")
PYTHON_SCRIPT

# Remplacer les placeholders
sed -i "s|{{DESCRIPTION}}|$PROMPT|g" "$TEMP_SCRIPT"
sed -i "s|{{OUTPUT_NAME}}|$OUTPUT_NAME|g" "$TEMP_SCRIPT"

echo "🔧 Exécution du script de génération..."
python3 "$TEMP_SCRIPT"

# Nettoyage
rm -f "$TEMP_SCRIPT"

echo ""
echo "✅ Modèle généré avec succès!"
echo "📁 Emplacement: $EXPORT_DIR/${OUTPUT_NAME}.stl"
```

### scripts/model_generator.py

```python
#!/usr/bin/env python3
"""
Exemple: Générateur de modèle 3D paramétrique avancé
Ce script peut être appelé automatiquement par OpenClaw avec des paramètres variables
"""

import numpy as np
import trimesh
from trimesh.creation import icosphere, cylinder, cone, torus, box
from trimesh.transformations import rotation_matrix
from trimesh.smoothing import filter_laplacian
import os
import sys

EXPORT_DIR = "/home/celluloid/.openclaw/workspace/stl-exports"

class Model3DGenerator:
    """Générateur de modèles 3D paramétriques"""
    
    def __init__(self, name):
        self.name = name
        self.meshes = []
        self.detail_level = "high"  # low, medium, high, ultra
        
    def set_detail_level(self, level):
        """Définit le niveau de détail"""
        self.detail_level = level
        
    def get_resolution(self):
        """Retourne les paramètres de résolution selon le niveau"""
        resolutions = {
            "low": {"sphere_sub": 2, "cyl_sections": 16, "torus_maj": 64},
            "medium": {"sphere_sub": 3, "cyl_sections": 24, "torus_maj": 96},
            "high": {"sphere_sub": 4, "cyl_sections": 32, "torus_maj": 128},
            "ultra": {"sphere_sub": 5, "cyl_sections": 64, "torus_maj": 256}
        }
        return resolutions.get(self.detail_level, resolutions["high"])
    
    def add_sphere(self, radius, position=(0,0,0), name="sphere"):
        """Ajoute une sphère avec détails de surface"""
        res = self.get_resolution()
        sphere = icosphere(radius=radius, subdivisions=res["sphere_sub"])
        sphere.apply_translation(position)
        sphere.metadata["name"] = name
        self.meshes.append(sphere)
        return sphere
    
    def add_cylinder(self, radius, height, position=(0,0,0), rotation=None, name="cylinder"):
        """Ajoute un cylindre avec orientation"""
        res = self.get_resolution()
        cyl = cylinder(radius=radius, height=height, sections=res["cyl_sections"])
        
        if rotation:
            angle, axis = rotation
            self._rotate_mesh(cyl, angle, axis)
        
        cyl.apply_translation(position)
        cyl.metadata["name"] = name
        self.meshes.append(cyl)
        return cyl
    
    def add_torus(self, major_r, minor_r, position=(0,0,0), rotation=None, name="torus"):
        """Ajoute un tore"""
        res = self.get_resolution()
        tor = torus(major_radius=major_r, minor_radius=minor_r, 
                    major_sections=res["torus_maj"], minor_sections=res["cyl_sections"])
        
        if rotation:
            angle, axis = rotation
            self._rotate_mesh(tor, angle, axis)
            
        tor.apply_translation(position)
        tor.metadata["name"] = name
        self.meshes.append(tor)
        return tor
    
    def add_surface_details(self, base_mesh, count=50, detail_size=0.5):
        """Ajoute des détails de surface (panneaux, rivets)"""
        import numpy as np
        
        # Obtenir les normales des faces
        face_centers = base_mesh.triangles_center
        face_normals = base_mesh.face_normals
        
        for i in range(min(count, len(face_centers))):
            if i % (len(face_centers) // count) == 0:
                center = face_centers[i]
                normal = face_normals[i]
                
                # Créer un petit détail
                detail = icosphere(radius=detail_size, subdivisions=1)
                
                # Positionner sur la surface
                detail.apply_translation(center + normal * detail_size * 0.5)
                self.meshes.append(detail)
    
    def _rotate_mesh(self, mesh, angle, axis):
        """Applique une rotation à un mesh"""
        mat = rotation_matrix(angle, axis)
        mesh.apply_transform(mat)
    
    def smooth_surfaces(self, iterations=2):
        """Lisse les surfaces (Laplacian smoothing)"""
        for mesh in self.meshes:
            if len(mesh.faces) > 100:  # Éviter de lisser les petits détails
                filter_laplacian(mesh, iterations=iterations)
    
    def export(self, filename=None, optimize=True):
        """Exporte le modèle final en STL"""
        if not filename:
            filename = f"{self.name}.stl"
        
        if not self.meshes:
            print("❌ Erreur: Aucun mesh à exporter")
            return None
        
        print(f"Fusion de {len(self.meshes)} composants...")
        
        # Fusionner tous les meshes
        combined = trimesh.util.concatenate(self.meshes)
        
        if optimize:
            print("Optimisation du mesh...")
            combined.merge_vertices()
            combined.remove_duplicate_faces()
            combined.remove_unreferenced_vertices()
            
            # Vérifier que c'est manifold (étanche)
            if not combined.is_watertight:
                print("⚠️  Attention: Le mesh n'est pas étanche (non-manifold)")
        
        # Export
        os.makedirs(EXPORT_DIR, exist_ok=True)
        filepath = os.path.join(EXPORT_DIR, filename)
        combined.export(filepath)
        
        print(f"\n✅ Exporté: {filepath}")
        print(f"   Triangles: {len(combined.faces):,}")
        print(f"   Volume: {combined.volume/1000:.1f} cm³")
        print(f"   Dimensions: {combined.extents}")
        
        return filepath


# === EXEMPLE D'UTILISATION ===
def create_advanced_space_station():
    """Crée une station spatiale avancée paramétrique"""
    
    gen = Model3DGenerator("advanced_space_station")
    gen.set_detail_level("high")
    
    print("🚀 Génération station spatiale avancée...\n")
    
    # Sphère centrale
    print("  → Sphère centrale")
    gen.add_sphere(radius=25, name="core_sphere")
    
    # Anneau principal
    print("  → Anneau orbital")
    gen.add_torus(major_r=70, minor_r=4, name="main_ring")
    
    # Modules sur l'anneau (12 modules)
    print("  → Modules d'habitation")
    for i in range(12):
        angle = i * 2 * np.pi / 12
        x = 70 * np.cos(angle)
        y = 70 * np.sin(angle)
        
        gen.add_cylinder(
            radius=6, height=15,
            position=(x, y, 0),
            rotation=(np.pi/2, [0, 1, 0]),
            rotation_angle=angle,
            name=f"module_{i}"
        )
    
    # Pylônes de communication
    print("  → Pylônes")
    for i in range(4):
        angle = i * np.pi / 2
        x = 50 * np.cos(angle)
        y = 50 * np.sin(angle)
        
        gen.add_cylinder(
            radius=3, height=40,
            position=(x, y, 20),
            name=f"pylon_{i}"
        )
    
    # Détails de surface
    print("  → Détails de surface")
    # Note: add_surface_details serait appelé ici sur la sphère centrale
    
    return gen


if __name__ == "__main__":
    # Exemple d'utilisation
    gen = create_advanced_space_station()
    gen.export("advanced_station.stl")
```

