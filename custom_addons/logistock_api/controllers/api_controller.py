from odoo import http
from odoo.http import request
import json

LOGISTOCK_API_KEY = 'logistock-secret-2026'

class LogistockApiController(http.Controller):

    def _check_api_key(self):
        headers = request.httprequest.headers
        api_key = headers.get('X-API-Key') or headers.get('x-api-key')
        
        if not api_key or api_key != LOGISTOCK_API_KEY:
            return False
        return True

    @http.route('/api/logistock/stock', 
                type='json', 
                auth='none', 
                methods=['GET', 'POST'], 
                csrf=False)
    def get_stock(self, **kwargs):
        """Endpoint 1 — Consulter le stock disponible par produit et par entrepôt"""
        if not self._check_api_key():
            return {'error': 'Unauthorized', 'code': 401}

        quants = request.env['stock.quant'].sudo().search([
            ('location_id.usage', '=', 'internal'),
            ('quantity', '>', 0)
        ])

        stock_list = []
        for quant in quants:
            warehouse = quant.location_id.warehouse_id
            if warehouse:
                stock_list.append({
                    'warehouse_id': warehouse.id,
                    'warehouse_name': warehouse.name,
                    'product_id': quant.product_id.id,
                    'product_name': quant.product_id.display_name,
                    'quantity': quant.quantity,
                    'uom': quant.product_uom_id.name
                })

        return {
            'status': 'success',
            'result': stock_list
        }

    @http.route('/api/logistock/transfert', 
                type='json', 
                auth='none', 
                methods=['POST'], 
                csrf=False)
    def create_transfert(self, **kwargs):
        """Endpoint 2 — Créer un transfert de stock"""
        if not self._check_api_key():
            return {'error': 'Unauthorized', 'code': 401}

        warehouse_id = kwargs.get('warehouse_id')
        product_id = kwargs.get('product_id')
        quantity = kwargs.get('quantity')
        motif = kwargs.get('motif', 'Transfert via API externe')

        if not all([warehouse_id, product_id, quantity]):
            return {'error': 'Missing parameters: warehouse_id, product_id and quantity are required.', 'code': 400}

        try:
            product = request.env['product.product'].sudo().browse(int(product_id))
            warehouse = request.env['stock.warehouse'].sudo().browse(int(warehouse_id))

            if not product.exists() or not warehouse.exists():
                return {'error': 'Product or Warehouse not found.', 'code': 44}

            picking_type = request.env['stock.picking.type'].sudo().search([
                ('warehouse_id', '=', warehouse.id),
                ('code', '=', 'internal')
            ], limit=1)

            if not picking_type:
                picking_type = request.env['stock.picking.type'].sudo().search([
                    ('warehouse_id', '=', warehouse.id)
                ], limit=1)

            if not picking_type:
                return {'error': 'No picking type configured for this warehouse.', 'code': 404}

            picking = request.env['stock.picking'].sudo().create({
                'picking_type_id': picking_type.id,
                'location_id': picking_type.default_location_src_id.id or warehouse.lot_stock_id.id,
                'location_dest_id': picking_type.default_location_dest_id.id or warehouse.lot_stock_id.id,
                'origin': motif,
            })

            request.env['stock.move'].sudo().create({
                'name': f"API: {product.name}",
                'product_id': product.id,
                'product_uom_qty': float(quantity),
                'product_uom': product.uom_id.id,
                'location_id': picking.location_id.id,
                'location_dest_id': picking.location_dest_id.id,
                'picking_id': picking.id,
            })

            picking.action_confirm()

            return {
                'status': 'success',
                'transfert_id': picking.id,
                'transfert_name': picking.name,
                'state': picking.state
            }

        except Exception as e:
            return {'error': str(e), 'code': 500}