# © 2026 Solvos Consultoría Informática (<http://www.solvos.es>)
# License LGPL-3 - See https://www.gnu.org/licenses/lgpl-3.0.html
from odoo import fields, models


class StockPickingType(models.Model):
    _inherit = "stock.picking.type"

    check_location_dest = fields.Boolean(
        string="Check Destination Location",
        default=False,
        help="If checked, transfers of this operation type cannot be "
        "validated when the destination location of an operation differs "
        "from the one planned in its stock move (sublocations of the "
        "planned location are accepted).",
    )
