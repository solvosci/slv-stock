# © 2026 Solvos Consultoría Informática (<http://www.solvos.es>)
# License LGPL-3.0 (https://www.gnu.org/licenses/lgpl-3.0.html)

from odoo import fields, models, api


class StockReturnPicking(models.TransientModel):
    _inherit = 'stock.return.picking'

    default_return_location_id = fields.Many2one(
        related='picking_id.picking_type_id.default_return_location_id',
    )

    @api.onchange('picking_id')
    def _onchange_picking_id(self):
        super()._onchange_picking_id()
        return_location_id = self.picking_id.picking_type_id.default_return_location_id
        if self.picking_id and return_location_id:
            self.location_id = return_location_id.id
