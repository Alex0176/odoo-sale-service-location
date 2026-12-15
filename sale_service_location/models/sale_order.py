# Copyright 2026 Biricon IT Services GmbH
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).
from odoo import api, fields, models


class SaleOrder(models.Model):
    _name = "sale.order"
    _inherit = ["sale.order", "sale.service.location.mixin"]

    service_location_id = fields.Many2one(
        "res.partner", string="Service Location", copy=True, index="btree_not_null", ondelete="restrict",
        compute="_compute_service_location_id", store=True, readonly=False, precompute=True,
        domain="[('id', 'child_of', partner_id), ('id', '!=', partner_id)]",
        help="A contact below the customer where the work is done or the goods go. "
        "Printed under the customer's address and passed on to the invoice.",
    )
    show_service_location = fields.Boolean(compute="_compute_show_service_location")

    @api.depends("partner_id")
    def _compute_service_location_id(self):
        for order in self:
            location = order.service_location_id
            if location and not (order.partner_id and location != order.partner_id
                                 and location.filtered_domain([("id", "child_of", order.partner_id.id)])):
                order.service_location_id = False

    @api.depends("partner_id", "company_id.use_service_location", "service_location_id")
    def _compute_show_service_location(self):
        for order in self:
            order.show_service_location = bool(
                order.partner_id and (order.company_id.use_service_location or order.service_location_id))

    def _prepare_invoice(self):
        vals = super()._prepare_invoice()
        if self.service_location_id:
            vals["service_location_id"] = self.service_location_id.id
        return vals
