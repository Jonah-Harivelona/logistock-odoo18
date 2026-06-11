from odoo import models

class ReportMouvement(models.AbstractModel):
    _name = 'report.logistock_report.report_mouvement_template'
    _description = 'Rapport Mouvements LogiStock'

    def _get_report_values(self, docids, data=None):
        docs = self.env['logistock.stock.report'].browse(docids)

        return {
            'doc_ids': docids,
            'doc_model': 'logistock.stock.report',
            'docs': docs,
            'data': data,
        }