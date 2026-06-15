# LogiStock Madagascar — Système de gestion d'entrepôt Odoo 18

## Contexte
LogiStock Madagascar est une entreprise fictive basée à Antananarivo,
Madagascar, spécialisée dans le stockage et la distribution de 
marchandises. Ce projet simule le déploiement d'un système de gestion 
d'entrepôt complet sur Odoo 18 avec contrôle d'accès avancé par rôle,
workflows de validation, rapports PDF et API REST.

## Modules développés

| Module | Description |
|---|---|
| `logistock_security` | Groupes d'accès et droits par rôle |
| `logistock_warehouse` | Extension entrepôts, emplacements et règles d'enregistrement |
| `logistock_operation` | Workflow de transfert et journal des opérations |
| `logistock_report` | Rapports PDF QWeb et tableau de bord analytique |
| `logistock_api` | Endpoints HTTP REST sécurisés par token |

## Prérequis

- Odoo 18 Community
- PostgreSQL 14+
- Python 3.10+

## Installation

1. Cloner le dépôt :
git clone https://github.com/Jonah-Harivelona/logistock-odoo18.git

2. Copier les modules dans ton dossier addons :
cp -r custom_addons/* /chemin/vers/odoo/custom_addons/

3. Ajouter le chemin dans odoo.conf :
addons_path = /chemin/vers/odoo/custom_addons

4. Installer les modules dans cet ordre depuis Odoo :
- logistock_security
- logistock_warehouse
- logistock_operation
- logistock_report
- logistock_api

## Utilisation de l'API

### Consulter le stock disponible
curl -X POST http://localhost:2026/api/logistock/stock \
  -H "X-API-Key: logistock-secret-2026" \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc": "2.0", "params": {}}'

### Créer un transfert
curl -X POST http://localhost:2026/api/logistock/transfert \
  -H "X-API-Key: logistock-secret-2026" \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc": "2.0", "params": {"warehouse_id": 1, "product_id": 3, "quantity": 10, "motif": "Test API"}}'

## Structure du projet

logistock-odoo18/
├── custom_addons/
│   ├── logistock_security/
│   ├── logistock_warehouse/
│   ├── logistock_operation/
│   ├── logistock_report/
│   └── logistock_api/
├── docs/
│   ├── cahier_des_charges.md
│   ├── architecture.md
│   └── BUGS.md
├── .gitignore
└── README.md

## Auteur
Jonah Harivelona
Étudiant M1 Informatique — Madagascar
2026