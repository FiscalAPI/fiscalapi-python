"""Importes de solo lectura de la factura: ``InvoiceItem.amount``, ``ItemTax.base`` y ``ItemTax.amount``, los totales
de traslados y retenciones (con su parte federal y local) y ``Invoice.local_taxes``.

Llegan en ``invoices.get_by_id(id, details=True)`` y en la respuesta de ``invoices.create``; al crear quedan en None y no
viajan en el cuerpo. La fixture ``invoice-detail-amounts.json`` es la respuesta real del API (envoltura incluida) de
una factura con IVA trasladado, IVA retenido e impuestos locales, capturada del back. Los mismos escenarios viven en
los SDK de .NET, Node.js, PHP y Java.
"""
from decimal import Decimal

from fiscalapi import Invoice, InvoiceIssuer, InvoiceItem, InvoiceRecipient, ItemTax, LocalTax

INVOICE_ID = "6f24aa46-32cc-4a1b-ad07-3e49be8609f8"
INVOICES_URL = "https://sdk-tests.fiscalapi.invalid/api/v4/invoices"
READ_ONLY_INVOICE_KEYS = {
    "totalTransferredTaxes",
    "totalWithheldTaxes",
    "totalFederalTransferredTaxes",
    "totalFederalWithheldTaxes",
    "totalLocalTransferredTaxes",
    "totalLocalWithheldTaxes",
    "localTaxes",
}
CREATED_INVOICE = {"succeeded": True, "message": "OK", "data": {"id": "7c1d2e3f-0000-4000-8000-0000000000b2"}}


def _invoice_to_create() -> Invoice:
    return Invoice(
        version_code="4.0",
        series="F",
        type_code="I",
        issuer=InvoiceIssuer(id="4b1c2d3e-0000-4000-8000-000000000002"),
        recipient=InvoiceRecipient(id="96b46762-d246-4a67-a562-510a25dbafa9"),
        items=[
            InvoiceItem(
                item_code="50211503",
                quantity=Decimal("1"),
                unit_price=Decimal("200.00"),
                tax_object_code="02",
                item_taxes=[ItemTax(tax_code="002", tax_type_code="Tasa", tax_rate=Decimal("0.160000"), tax_flag_code="T")],
            )
        ],
    )


def test_create_does_not_send_the_read_only_amounts(client, fake_api):
    fake_api.respond_with(CREATED_INVOICE)

    client.invoices.create(_invoice_to_create())

    [request] = fake_api.requests
    body = request["json"]
    assert READ_ONLY_INVOICE_KEYS.isdisjoint(body)
    [item] = body["items"]
    assert "amount" not in item
    [tax] = item["itemTaxes"]
    assert "amount" not in tax
    assert "base" not in tax


def test_get_by_id_with_details_reads_the_item_and_tax_amounts(client, fake_api, api_json):
    fake_api.respond_with(api_json("invoice-detail-amounts.json"))

    response = client.invoices.get_by_id(INVOICE_ID, details=True)

    assert fake_api.requests[0]["url"] == f"{INVOICES_URL}/{INVOICE_ID}?details=true"
    assert response.succeeded is True
    items = response.data.items
    assert [item.amount for item in items] == [Decimal("34083.625000"), Decimal("2006.800000"), Decimal("7504.500000")]
    assert [[(tax.base, tax.amount) for tax in item.item_taxes] for item in items] == [
        [(Decimal("33827.775000"), Decimal("5412.444000"))],
        [(Decimal("1750.950000"), Decimal("280.152000"))],
        [(Decimal("7504.500000"), Decimal("1200.720000")), (Decimal("7504.500000"), Decimal("800.474997"))],
    ]
    withheld_iva = items[2].item_taxes[1]
    assert (withheld_iva.tax_rate, withheld_iva.tax_flag_code) == (Decimal("0.106666"), "R")


def test_get_by_id_with_details_reads_the_transferred_and_withheld_totals(client, fake_api, api_json):
    fake_api.respond_with(api_json("invoice-detail-amounts.json"))

    invoice = client.invoices.get_by_id(INVOICE_ID, details=True).data

    assert invoice.total_transferred_taxes == Decimal("6893.320000")
    assert invoice.total_withheld_taxes == Decimal("822.470000")
    assert invoice.total_federal_transferred_taxes == Decimal("6893.320000")
    assert invoice.total_federal_withheld_taxes == Decimal("800.470000")
    assert invoice.total_local_transferred_taxes == Decimal("0.00")
    assert invoice.total_local_withheld_taxes == Decimal("22.00")
    assert invoice.total_federal_withheld_taxes + invoice.total_local_withheld_taxes == invoice.total_withheld_taxes


def test_get_by_id_with_details_reads_the_local_taxes(client, fake_api, api_json):
    fake_api.respond_with(api_json("invoice-detail-amounts.json"))

    invoice = client.invoices.get_by_id(INVOICE_ID, details=True).data

    assert invoice.local_taxes == [
        LocalTax(tax_name="CEDULAR", tax_rate=Decimal("3.00"), tax_amount=Decimal("6.00"), tax_flag_code="R"),
        LocalTax(tax_name="ISH", tax_rate=Decimal("8.00"), tax_amount=Decimal("16.00"), tax_flag_code="R"),
    ]
    assert invoice.tenant_id == "3f1c2a7e-5b4d-4e6f-9a8b-0c1d2e3f4a5b"


def test_without_details_the_federal_and_local_totals_stay_none(client, fake_api, api_json):
    body = api_json("invoice-detail-amounts.json")
    for key in ("totalFederalTransferredTaxes", "totalFederalWithheldTaxes", "totalLocalTransferredTaxes", "totalLocalWithheldTaxes", "localTaxes"):
        body["data"][key] = None
    fake_api.respond_with(body)

    invoice = client.invoices.get_by_id(INVOICE_ID).data

    assert fake_api.requests[0]["url"] == f"{INVOICES_URL}/{INVOICE_ID}"
    assert invoice.total_transferred_taxes == Decimal("6893.320000")
    assert invoice.total_federal_transferred_taxes is None
    assert invoice.total_local_withheld_taxes is None
    assert invoice.local_taxes is None
