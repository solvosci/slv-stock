# © 2026 Solvos Consultoría Informática (<http://www.solvos.es>)
# License LGPL-3 - See https://www.gnu.org/licenses/lgpl-3.0.html
from odoo import _, api, fields, models
from odoo.exceptions import AccessError, UserError


class StockPicking(models.Model):
    _inherit = "stock.picking"

    check_location_dest = fields.Boolean(
        string="Only Accept Planned Destination Location",
        compute="_compute_check_location_dest",
        store=True,
        readonly=False,
        copy=False,
        help="If checked, this transfer cannot be validated when the "
        "destination location of an operation differs from the one planned "
        "in its stock move (sublocations of the planned location are "
        "accepted). Defaults to the value of the operation type; only "
        "Inventory Managers can change it.",
    )

    is_stock_manager = fields.Boolean(
        compute="_compute_is_stock_manager"
        )

    def _compute_is_stock_manager(self):
        self.ensure_one()
        self.is_stock_manager = self.env.user.has_group("stock.group_stock_manager")

    @api.depends("picking_type_id", "picking_type_id.check_location_dest")
    def _compute_check_location_dest(self):
        for picking in self.filtered(lambda p: p.state not in ("done", "cancel")):
            picking.check_location_dest = picking.picking_type_id.check_location_dest

    @api.model
    def _check_can_set_check_location_dest(self, vals):
        if "check_location_dest" not in vals or self.env.su:
            return
        if not self.is_stock_manager:
            raise AccessError(
                _("Only Inventory Managers can change the destination location check.")
            )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            self._check_can_set_check_location_dest(vals)
        return super().create(vals_list)

    def write(self, vals):
        self._check_can_set_check_location_dest(vals)
        return super().write(vals)

    def _action_done(self):
        self._check_location_dest_on_done()
        return super()._action_done()

    def _check_location_dest_on_done(self):
        for picking in self.filtered("check_location_dest"):
            wrong_lines = picking._get_move_lines_wrong_location_dest()
            if wrong_lines:
                raise UserError(
                    picking._prepare_location_dest_error_message(wrong_lines)
                )

    def _get_move_lines_wrong_location_dest(self):
        """Processed lines whose destination is not the planned one."""
        self.ensure_one()
        return self.move_line_ids.filtered(
            lambda line: line.qty_done > 0 and not line._is_location_dest_allowed()
        )

    def _prepare_location_dest_error_message(self, wrong_lines):
        self.ensure_one()
        details = "\n".join(
            _(
                "- %(product)s: planned '%(planned)s', got '%(actual)s'",
                product=line.product_id.display_name,
                planned=line._get_planned_location_dest().display_name,
                actual=line.location_dest_id.display_name,
            )
            for line in wrong_lines
        )
        return _(
            "Transfer %(picking)s cannot be validated: its destination "
            "location check forbids a destination different from the "
            "planned one.\n%(details)s",
            picking=self.name,
            details=details,
        )
