"""Los pagos solo viajan en ``complement.payment``: la API no lee ``payments`` en la raíz de la factura."""
import fiscalapi
from fiscalapi import Invoice


def test_invoice_has_no_root_payments():
    assert "payments" not in Invoice.model_fields


def test_root_payment_model_is_not_exported():
    assert not hasattr(fiscalapi, "InvoicePayment")
