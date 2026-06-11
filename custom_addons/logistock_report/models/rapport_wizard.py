from odoo import models, fields, api
from odoo.exceptions import ValidationError

class LogistockRapport(models.TransientModel):
    _name = 'logistock.rapport'
    _description = 'Assistant de Rapport LogiStock'

    warehouse_id = fields.Many2one('stock.warehouse', string='Entrepôt', required=True)
    date_debut = fields.Date(string='Date de Début', required=True, default=fields.Date.context_today)
    date_fin = fields.Date(string='Date de Fin', required=True, default=fields.Date.context_today)
    type_rapport = fields.Selection([
        ('mouvements', 'Mouvements'),
        ('inventaire', 'Inventaire')
    ], string='Type de Rapport', default='mouvements', required=True)

    @api.constrains('date_debut', 'date_fin')
    def _check_dates(self):
        for record in self:
            if record.date_debut > record.date_fin:
                raise ValidationError("La date de début ne peut pas être supérieure à la date de fin.")
            
   
    def action_imprimer_mouvements(self):
        self.ensure_one()
        
        domain = [
            ('warehouse_id', '=', self.warehouse_id.id),
            ('date', '>=', self.date_debut),
            ('date', '<=', self.date_fin),
            ('state', '=', 'done')
        ]
        docs = self.env['logistock.stock.report'].search(domain)
        
        return self.env.ref('logistock_report.action_report_mouvement').report_action(docs)
        
    def action_imprimer_inventaire(self):
        self.ensure_one()
        
        locations = self.env['stock.location'].search([('warehouse_id', '=', self.warehouse_id.id)])
        quants = self.env['stock.quant'].search([('location_id', 'in', locations.ids), ('quantity', '>', 0)])
        
        data = {
            'ids': quants.ids,
            'model': 'stock.quant',
            'form': {
                'warehouse_name': self.warehouse_id.name,
                'warehouse_manager': self.warehouse_id.partner_id.name or 'Non spécifié',
                'date_impression': fields.Date.context_today(self),
            }
        }
        return self.env.ref('logistock_report.action_report_inventaire').report_action(quants, data=data)