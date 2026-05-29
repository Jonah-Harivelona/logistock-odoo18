# Cahier des charges technique
## LogiStock Madagascar — Système de gestion d'entrepôt sur Odoo 18

---

1. Présentation du contexte

**Entreprise :** LogiStock Madagascar
**Secteur :** Stockage et distribution de marchandises
**Localisation :** Antananarivo, Madagascar
**Taille :** 20 personnes réparties en 3 rôles distincts
**Activité :** LogiStock Madagascar est une entreprise spécialisée dans 
la gestion d'entrepôts et la distribution de marchandises pour des 
clients PME et industriels basés à Antananarivo. Elle gère plusieurs 
entrepôts physiques avec des équipes dédiées par site.

**Rôles utilisateurs :**

| Rôle | Responsabilités |
|---|---|
| Magasinier | Réception, rangement et préparation des marchandises |
| Responsable entrepôt | Supervision des opérations, validation des transferts, reporting |
| Directeur logistique | Vision globale, configuration des entrepôts, accès complet |

---

## 2. Problématique

Aujourd'hui LogiStock Madagascar gère toutes ses opérations manuellement :

- Aucun contrôle sur les accès — tous les employés voient 
  toutes les données de tous les entrepôts
- Les magasiniers peuvent modifier ou supprimer des données 
  sensibles sans restriction
- Les transferts de stock ne suivent aucun workflow de validation
- Aucune traçabilité des mouvements de marchandises
- Les rapports sont faits sur Excel, souvent erronés
- Aucune intégration avec les systèmes externes des clients

**Objectif :** Déployer sur Odoo 18 un système de gestion d'entrepôt 
multi-utilisateurs avec un contrôle d'accès strict par rôle, des 
workflows de validation, des rapports automatisés et une API HTTP 
pour intégration externe.

---

## 3. Périmètre fonctionnel

### Gestion des accès
- Créer trois groupes d'accès distincts : Magasinier, 
  Responsable entrepôt, Directeur logistique
- Chaque utilisateur ne voit que les données de son entrepôt
- Les boutons et champs sensibles sont masqués selon le rôle

### Gestion des entrepôts
- Gérer plusieurs entrepôts avec des informations spécifiques
- Gérer les emplacements au sein de chaque entrepôt
- Affecter un responsable à chaque entrepôt
- Suivre la capacité et le taux d'occupation de chaque entrepôt

### Gestion des opérations
- Créer des transferts de stock entre emplacements
- Workflow de validation : Brouillon → Confirmé → Validé
- Seul le Responsable entrepôt peut valider un transfert
- Historique complet des opérations par entrepôt

### Rapports
- Rapport PDF des mouvements de stock par entrepôt
- Rapport PDF d'inventaire par emplacement
- Tableau de bord analytique avec vues pivot et graph

### API HTTP
- Endpoint pour consulter le stock disponible par produit
- Endpoint pour créer un transfert depuis un système externe
- Sécurisation des endpoints par token

---

## 4. Périmètre technique

### Modules Odoo natifs utilisés

| Module natif | Rôle |
|---|---|
| `stock.warehouse` | Base des entrepôts |
| `stock.location` | Emplacements dans les entrepôts |
| `stock.picking` | Transferts de stock |
| `stock.move` | Mouvements de marchandises |
| `res.users` | Utilisateurs et groupes |
| `mail.thread` | Traçabilité et chatter |

### Modules custom à créer

| Module custom | Rôle |
|---|---|
| `logistock_security` | Groupes d'accès, règles par rôle, règles d'enregistrement |
| `logistock_warehouse` | Extension entrepôt et emplacements |
| `logistock_operation` | Workflows de transfert personnalisés |
| `logistock_report` | Rapports QWeb stock et mouvements |
| `logistock_api` | Endpoints HTTP pour intégration externe |

---

## 5. Modèle de données

### Modèles étendus

stock.warehouse (étendu)
├── x_responsable_id : many2one → res.users
├── x_capacite_max : float
├── x_taux_occupation : float (computed)
└── x_actif : boolean
stock.picking (étendu)
├── x_motif_transfert : char
├── x_priorite_custom : selection (Normal, Urgent, Critique)
└── x_valideur_id : many2one → res.users
stock.location (étendu)
├── x_type_emplacement : selection (Stockage, Réception, Expédition)
└── x_capacite : float

### Modèles créés
logistock.operation.log (Model)
├── picking_id : many2one → stock.picking
├── user_id : many2one → res.users
├── date_operation : datetime
├── action : selection (Création, Confirmation, Validation, Annulation)
└── note : text
logistock.rapport (TransientModel)
├── warehouse_id : many2one → stock.warehouse
├── date_debut : date
├── date_fin : date
└── type_rapport : selection (Mouvements, Inventaire)

### Relations entre modèles
res.users
↓ x_responsable_id
stock.warehouse (étendu)
↓
stock.location (étendu)
↓
stock.picking (étendu)
↓
stock.move
↓
logistock.operation.log
logistock.rapport (wizard)
→ génère → Rapport PDF QWeb

### Groupes de sécurité et permissions
logistock.group_magasinier
├── stock.warehouse : lecture seule (son entrepôt uniquement)
├── stock.picking : lecture + création
├── stock.move : lecture + création
└── logistock.operation.log : lecture
logistock.group_responsable
├── stock.warehouse : lecture + écriture (son entrepôt)
├── stock.picking : lecture + création + validation
├── stock.move : accès complet
├── logistock.operation.log : accès complet
└── Rapports : accès complet
logistock.group_directeur
├── Accès complet à tous les modèles
├── Tous les entrepôts visibles
├── Configuration des entrepôts
└── API HTTP : accès complet