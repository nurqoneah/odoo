from odoo import models, fields, api

class StockMoveLine(models.Model):
    _inherit = 'stock.move.line'

    quantity_balance = fields.Float(
        string='Saldo Akhir',
        compute='_compute_quantity_balance',
        store=True,
    )

    @api.depends('product_id', 'location_id', 'location_dest_id', 'quantity')
    def _compute_quantity_balance(self):
        for line in self:
            # Logika untuk menghitung saldo akhir
            earlier_moves = self.env['stock.move.line'].search([
                ('product_id', '=', line.product_id.id),
                '|',
                ('date', '<', line.date),
                '&', ('date', '=', line.date), ('id', '<', line.id),
            ], order='date asc, id asc')

            current_balance = sum(
                move.quantity if move.location_dest_id.usage == 'internal' else -move.quantity
                for move in earlier_moves
            )

            if line.location_dest_id.usage == 'internal':
                line.quantity_balance = current_balance + line.quantity
            elif line.location_id.usage == 'internal':
                line.quantity_balance = current_balance - line.quantity
            else:
                line.quantity_balance = current_balance