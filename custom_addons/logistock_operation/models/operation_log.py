from odoo import models, fields

class OperationLog(models.Model):
    _name = 'logistock.operation.log'
    _description = 'Journal des opérations LogiStock'
    _order = 'date_operation desc'

    picking_id = fields.Many2one(
        'stock.picking',
        string='Transfert',
        required=True,
        ondelete='cascade'
    )

    user_id = fields.Many2one(
        'res.users',
        string='Utilisateur',
        default=lambda self: self.env.user,
        required=True
    )

    date_operation = fields.Datetime(
        string='Date opération',
        default=fields.Datetime.now,
        required=True
    )

    action = fields.Selection([
        ('creation', 'Création'),
        ('confirmation', 'Confirmation'),
        ('validation', 'Validation'),
        ('annulation', 'Annulation'),
    ], required=True)

    note = fields.Text()