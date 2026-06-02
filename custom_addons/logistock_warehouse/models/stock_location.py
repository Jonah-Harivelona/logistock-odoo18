from odoo import models, fields

class StockLocation(models.Model):
    _inherit = 'stock.location'

    x_type_emplacement = fields.Selection([
        ('stockage', 'Stockage'),
        ('reception', 'Réception'),
        ('expedition', 'Expédition')
    ], string='Type d\'emplacement')
    
    x_capacite = fields.Float(
        string='Capacité'
    )