{
    'name': 'LogiStock Report',
    'version': '18.0.1.0',  
    'depends': ['stock', 'logistock_operation',], 
    'author': 'Jonah Harivelona',
    'category': 'Inventory',
    'data': [
        'security/ir.model.access.csv',
        
        'report/mouvement_report.xml',
        'report/inventaire_report.xml',
        
        'views/rapport_wizard_view.xml',
        'views/stock_report_view.xml',
    ],
    'installable': True,
    'license': 'LGPL-3',
}