{
    'name': 'LogiStock Operation',
    'version': '18.0.1.0',  
    'depends': ['stock', 'logistock_warehouse'], 
    'author': 'Jonah Harivelona',
    'category': 'Inventory',
    'data': [
        'security/ir.model.access.csv',
        'views/stock_picking_view.xml',
        'views/operation_log_view.xml',
    ],
    'installable': True,
    'license': 'LGPL-3',
}