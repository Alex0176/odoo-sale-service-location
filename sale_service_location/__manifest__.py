# Copyright 2026 Biricon IT Services GmbH
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).
{
    "name": "Service Location on Quotations, Orders and Invoices",
    "summary": "Pick a contact below the customer as the place of service and print it under the customer's "
    "address on quotations, orders and invoices",
    "version": "19.0.1.0.0",
    "category": "Sales",
    "author": "Biricon IT Services GmbH",
    "website": "https://github.com/Alex0176/odoo-sale-service-location",
    "license": "LGPL-3",
    "depends": ["sale", "account"],
    "data": [
        "views/res_company_views.xml",
        "views/sale_order_views.xml",
        "views/account_move_views.xml",
        "report/sale_order_report.xml",
        "report/account_move_report.xml",
    ],
    "installable": True,
}
