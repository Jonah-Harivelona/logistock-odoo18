from odoo import models, fields, tools

class LogistockStockReport(models.Model):
    _name = 'logistock.stock.report'
    _description = 'Tableau de Bord des Stocks LogiStock'
    _auto = False
    _order = 'date desc'

    warehouse_id = fields.Many2one('stock.warehouse', string='Entrepôt', readonly=True)
    product_id = fields.Many2one('product.product', string='Produit', readonly=True)
    location_id = fields.Many2one('stock.location', string='Emplacement', readonly=True)
    qty_done = fields.Float(string='Quantité Mouvementée', readonly=True)
    date = fields.Date(string='Date du mouvement', readonly=True)
    state = fields.Selection([
        ('draft', 'Brouillon'),
        ('waiting', 'En attente d\'une autre opération'),
        ('confirmed', 'En attente de disponibilité'),
        ('assigned', 'Prêt'),
        ('done', 'Fait'),
        ('cancel', 'Annulé'),
    ], string='État du transfert', readonly=True)
    
    def init(self):
        tools.drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute("""
            CREATE OR REPLACE VIEW %s AS (
                SELECT
                    sml.id AS id,
                    spt.warehouse_id AS warehouse_id,
                    sml.product_id AS product_id,
                    sml.location_dest_id AS location_id,
                    sml.quantity AS qty_done,
                    CAST(sml.date AS DATE) AS date,
                    sp.state AS state
                FROM
                    stock_move_line sml
                JOIN
                    stock_picking sp ON sml.picking_id = sp.id
                JOIN
                    stock_picking_type spt ON sp.picking_type_id = spt.id
                WHERE
                    sml.state = 'done'
            )
        """ % self._table)