{
    'name': 'LogiStock security',
    'version': '18.0.1.0',  
    'depends': ['stock', 'mail'], 
    'author': 'Jonah Harivelona',
    'category': 'Inventory',
    'data': [
        'security/logistock_groups.xml',
        'security/ir.model.access.csv',
        #'security/logistock_record_rules.xml',
    ],
    'installable': True,
    'license': 'LGPL-3',
}