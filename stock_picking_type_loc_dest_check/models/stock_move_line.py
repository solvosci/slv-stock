# © 2026 Solvos Consultoría Informática (<http://www.solvos.es>)
# License LGPL-3 - See https://www.gnu.org/licenses/lgpl-3.0.html
from odoo import models


class StockMoveLine(models.Model):
    _inherit = "stock.move.line"

    def _get_planned_location_dest(self):
        self.ensure_one()
        return self.move_id.location_dest_id or self.picking_id.location_dest_id

    def _is_location_dest_allowed(self):
        self.ensure_one()
        planned = self._get_planned_location_dest()
        if not planned:
            return True
        return self.location_dest_id.parent_path.startswith(planned.parent_path)
