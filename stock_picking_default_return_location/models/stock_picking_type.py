# © 2026 Solvos Consultoría Informática (<http://www.solvos.es>)
# License LGPL-3.0 (https://www.gnu.org/licenses/lgpl-3.0.html)

from odoo import fields, models


class StockPickingType(models.Model):
    _inherit = 'stock.picking.type'

    default_return_location_id = fields.Many2one(
        'stock.location',
        domain="[('return_location', '=', True)]"
    )
