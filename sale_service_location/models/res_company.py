# Copyright 2026 Biricon IT Services GmbH
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).
from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    use_service_location = fields.Boolean(
        string="Service Location on Documents",
        help="Show the field 'Service Location' on quotations, orders and customer invoices. "
        "Documents that already carry a service location keep printing it when this is switched off.",
    )
