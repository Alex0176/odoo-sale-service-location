# Copyright 2026 Biricon IT Services GmbH
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).
from odoo import api, models
from odoo.exceptions import ValidationError


class ServiceLocationMixin(models.AbstractModel):
    """The check shared by quotations/orders and invoices: the service location is a contact BELOW the customer."""

    _name = "sale.service.location.mixin"
    _description = "Service Location Check"

    @api.constrains("service_location_id", "partner_id")
    def _check_service_location(self):
        for rec in self:
            location = rec.service_location_id
            if location and (not rec.partner_id or location == rec.partner_id
                             or not location.filtered_domain([("id", "child_of", rec.partner_id.id)])):
                raise ValidationError(self.env._(
                    "The service location must be a contact below the customer (%(customer)s).",
                    customer=rec.partner_id.display_name or "-"))
