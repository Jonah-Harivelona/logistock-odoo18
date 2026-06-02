from odoo import models, fields, api

class StockWarehouse(models.Model):
    _inherit = 'stock.warehouse'

    x_responsable_id = fields.Many2one(
        'res.users', 
        string='Responsable'
    )
    x_capacite_max = fields.Float(
        string='Capacité Maximale'
    )
    x_taux_occupation = fields.Float(
        string='Taux d\'occupation (%)', 
        compute='_compute_x_taux_occupation', 
        store=True
    )
    x_actif = fields.Boolean(
        string='Actif', 
        default=True
    )

    @api.depends('x_capacite_max', 'lot_stock_id')
    def _compute_x_taux_occupation(self):
        for warehouse in self:
            if not warehouse.x_capacite_max or warehouse.x_capacite_max == 0:
                warehouse.x_taux_occupation = 0.0
                continue
            
            # Compte des mouvements de stock actifs (statuts : 'assigned', 'confirmed', 'partially_available')
            # liés à l'emplacement principal de ce magasin
            mouvements_actifs = self.env['stock.move'].search_count([
                ('warehouse_id', '=', warehouse.id),
                ('state', 'in', ['confirmed', 'partially_available', 'assigned'])
            ])
            
            # Calcul du ratio
            warehouse.x_taux_occupation = (mouvements_actifs / warehouse.x_capacite_max) * 100