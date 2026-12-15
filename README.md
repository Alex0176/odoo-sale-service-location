# Service Location / Leistungsort (Odoo 19)

**Module:** `sale_service_location` · **Version:** 19.0.1.0.0 · **License:** LGPL-3 · **Depends on:** `sale`, `account`

## English

Quotations, sales orders and customer invoices get an optional field **Service Location**: a contact that is
created *below* the chosen customer (a building, a site, a branch). It is printed next to the customer's address,
as two columns (main address left, "Delivery address / place of service" right) without touching the rest of the document. The choice travels from the quotation
to the order and on to the invoice.

* Field on `sale.order` and `account.move`; the domain offers only contacts below the customer (not the customer itself).
  A server-side check refuses any other contact; changing the customer clears a no longer matching location.
* Switch **Service Location on Documents** on the company form (behind the tax ID). The field is only shown when the
  switch is on and a customer is chosen. On invoices only for customer invoices and credit notes, editable in draft.
  A document that already carries a location keeps showing and printing it when the switch is turned off.
* A new location can be created straight from the field (parent and type are pre-set).
* Printing: one block under the customer's address on the quotation/order and in each of the three address variants of
  the invoice. The invoice template is extended below the address only; the payment communication part is left alone
  so that other report views keep validating.
* Duplicating a document keeps the location. Translations: German (`de.po`).

Install: copy the folder `sale_service_location` into an addons path, update the app list, install, switch on the
company option.

## Deutsch

Angebote, Aufträge und Ausgangsrechnungen erhalten das optionale Feld **Leistungsort**: ein Kontakt, der *unterhalb*
des gewählten Kunden angelegt ist (Objekt, Baustelle, Filiale). Er wird unter der Kundenadresse als zwei Spalten (Hauptadresse links, Lieferadresse / Auftragsort rechts)
ohne den Rest des Belegs zu verändern. Die Auswahl wird vom Angebot in den Auftrag und
in die Rechnung übernommen.

* Feld an `sale.order` und `account.move`; angeboten werden nur Kontakte unterhalb des Kunden (nicht der Kunde selbst).
  Eine Prüfung auf dem Server weist andere Kontakte ab; ein Kundenwechsel leert einen nicht mehr passenden Leistungsort.
* Schalter **Leistungsort auf Belegen** im Unternehmensformular (hinter der UID). Das Feld erscheint nur bei
  eingeschaltetem Schalter und gewähltem Kunden; bei Rechnungen nur für Ausgangsrechnungen und Gutschriften, im Entwurf
  bearbeitbar. Ein Beleg, der schon einen Leistungsort trägt, zeigt und druckt ihn auch bei ausgeschaltetem Schalter.
* Ein neuer Leistungsort lässt sich direkt im Feld anlegen (Elternkontakt und Typ sind vorbelegt).
* Druck: ein Block unter der Kundenadresse im Angebot/Auftrag und in allen drei Adressvarianten der Rechnung. Die
  Rechnungsvorlage wird nur unterhalb der Adresse erweitert; der Zahlungsmitteilungs-Teil bleibt unberührt, damit
  andere Berichtsansichten weiter validieren.
* Duplizieren übernimmt den Leistungsort. Übersetzung: Deutsch (`de.po`).

Installation: Ordner `sale_service_location` in einen Addons-Pfad kopieren, Apps-Liste aktualisieren, installieren,
Firmenoption einschalten.

## Tests

`odoo-bin -d <db> -i sale_service_location --test-enable --test-tags /sale_service_location --stop-after-init`
