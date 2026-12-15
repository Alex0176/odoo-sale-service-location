# Copyright 2026 Biricon IT Services GmbH
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).
from odoo import api, fields, models


class AccountMove(models.Model):
    _name = "account.move"
    _inherit = ["account.move", "sale.service.location.mixin"]

    service_location_id = fields.Many2one(
        "res.partner", string="Service Location", copy=True, index="btree_not_null", ondelete="restrict",
        compute="_compute_service_location_id", store=True, readonly=False, precompute=True,
        domain="[('id', 'child_of', partner_id), ('id', '!=', partner_id)]",
        help="A contact below the customer where the work was done or the goods went. "
        "Printed under the customer's address.",
    )
    show_service_location = fields.Boolean(compute="_compute_show_service_location")

    @api.depends("partner_id")
    def _compute_service_location_id(self):
        for move in self:
            location = move.service_location_id
            if location and not (move.partner_id and location != move.partner_id
                                 and location.filtered_domain([("id", "child_of", move.partner_id.id)])):
                move.service_location_id = False

    @api.depends("partner_id", "move_type", "company_id.use_service_location", "service_location_id")
    def _compute_show_service_location(self):
        for move in self:
            move.show_service_location = bool(
                move.partner_id and move.move_type in ("out_invoice", "out_refund")
                and (move.company_id.use_service_location or move.service_location_id))
