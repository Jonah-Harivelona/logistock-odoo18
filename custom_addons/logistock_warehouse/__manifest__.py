{
    'name': 'LogiStock Warehouse',
    'version': '18.0.1.0',  
    'depends': ['stock', 'logistock_security'], 
    'author': 'Jonah Harivelona',
    'category': 'Inventory',
    'data': [
        'security/logistock_record_rules.xml',
        'views/stock_warehouse_view.xml',
        'views/stock_location_view.xml',
        
    ],
    'installable': True,
    'license': 'LGPL-3',
}