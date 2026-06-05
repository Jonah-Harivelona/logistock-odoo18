from odoo import models, fields


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    x_motif_transfert = fields.Char(
        string='Motif du transfert'
    )

    x_priorite_custom = fields.Selection([
        ('normal', 'Normal'),
        ('urgent', 'Urgent'),
        ('critique', 'Critique'),
    ], string='Priorité')

    x_valideur_id = fields.Many2one(
        'res.users',
        string='Validé par',
        readonly=True
    )
    
    def action_confirmer_logistock(self):
        self.ensure_one()

        self.action_confirm()
        self.action_assign()

        self.env['logistock.operation.log'].create({
            'picking_id': self.id,
            'user_id': self.env.user.id,
            'action': 'confirmation',
            'note': 'Confirmation LogiStock'
        })

        return True
    
    
    def action_valider_logistock(self):
        self.ensure_one()

        result = self.button_validate()

        self.x_valideur_id = self.env.user.id

        self.env['logistock.operation.log'].create({
            'picking_id': self.id,
            'user_id': self.env.user.id,
            'action': 'validation',
            'note': 'Validation LogiStock'
        })

        return result