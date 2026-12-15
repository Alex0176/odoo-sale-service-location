# Copyright 2026 Biricon IT Services GmbH
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).
from odoo import Command
from odoo.exceptions import ValidationError
from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestServiceLocation(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        cls.company.use_service_location = True
        cls.customer = cls.env["res.partner"].create({
            "name": "Example Customer Ltd", "is_company": True, "street": "Main Street 1", "city": "Sampletown",
            "zip": "1000", "country_id": cls.env.ref("base.at").id})
        cls.location = cls.env["res.partner"].create({
            "name": "Example Building North", "type": "other", "parent_id": cls.customer.id,
            "street": "Harbour Road 7", "city": "Placeville", "zip": "2000",
            "country_id": cls.env.ref("base.at").id})
        cls.stranger = cls.env["res.partner"].create({"name": "Unrelated Contact", "type": "other"})
        cls.product = cls.env["product.product"].create({
            "name": "Example Service", "type": "service", "list_price": 100.0})

    def _order(self, **vals):
        return self.env["sale.order"].create(dict({
            "partner_id": self.customer.id,
            "order_line": [Command.create({"product_id": self.product.id, "product_uom_qty": 1})],
        }, **vals))

    def test_choose_a_contact_below_the_customer(self):
        order = self._order(service_location_id=self.location.id)
        self.assertEqual(order.service_location_id, self.location)
        self.assertTrue(order.show_service_location)

    def test_other_contacts_are_refused(self):
        with self.assertRaises(ValidationError):
            self._order(service_location_id=self.stranger.id)
        with self.assertRaises(ValidationError):
            self._order(service_location_id=self.customer.id)  # the customer itself is no separate location

    def test_changing_the_customer_drops_the_location(self):
        order = self._order(service_location_id=self.location.id)
        order.partner_id = self.stranger
        self.assertFalse(order.service_location_id)

    def test_switch_hides_the_field_but_keeps_a_value(self):
        self.company.use_service_location = False
        empty = self._order()
        self.assertFalse(empty.show_service_location)
        used = self._order(service_location_id=self.location.id)
        self.assertTrue(used.show_service_location, "a document that carries a location keeps showing it")

    def test_quotation_to_order_to_invoice(self):
        order = self._order(service_location_id=self.location.id)
        order.action_confirm()
        invoice = order._create_invoices()
        self.assertEqual(invoice.service_location_id, self.location)
        copy = order.copy()
        self.assertEqual(copy.service_location_id, self.location, "a duplicate keeps the location")

    def test_invoice_field_only_for_customer_invoices(self):
        bill = self.env["account.move"].create({"move_type": "in_invoice", "partner_id": self.customer.id})
        self.assertFalse(bill.show_service_location)
        invoice = self.env["account.move"].create({
            "move_type": "out_invoice", "partner_id": self.customer.id, "service_location_id": self.location.id})
        self.assertTrue(invoice.show_service_location)
        with self.assertRaises(ValidationError):
            invoice.service_location_id = self.stranger

    def test_order_print_contains_the_location(self):
        order = self._order(service_location_id=self.location.id)
        html = self.env["ir.actions.report"]._render_qweb_html("sale.report_saleorder", order.ids)[0].decode()
        self.assertIn("Harbour Road 7", html)
        self.assertIn("Example Building North", html)
        self.assertIn("Main address:", html)
        self.assertIn("Delivery address / place of service:", html)
        self.assertEqual(html.count("Main street 1".replace("street", "Street")), 1, "customer address printed once")
        plain = self._order()
        html = self.env["ir.actions.report"]._render_qweb_html("sale.report_saleorder", plain.ids)[0].decode()
        self.assertNotIn("Harbour Road 7", html)
        self.assertNotIn("Main address:", html)
        self.assertNotIn('name="service_location"', html)

    def test_invoice_print_contains_the_location(self):
        order = self._order(service_location_id=self.location.id)
        order.action_confirm()
        invoice = order._create_invoices()
        invoice.action_post()
        html = self.env["ir.actions.report"]._render_qweb_html("account.report_invoice", invoice.ids)[0].decode()
        self.assertIn("Harbour Road 7", html)
        self.assertIn("Example Building North", html)
        self.assertIn("Main address:", html)
        self.assertEqual(html.count('name="service_location"'), 1, "printed once")
        self.assertEqual(html.count("Main Street 1"), 1, "customer address printed once")
