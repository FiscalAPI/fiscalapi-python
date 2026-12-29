"""El SDK no supone el tipo de cambio y envía los datos del comprobante SPEI solo si se asignan.

Sin asignarlo, el tipo de cambio no viaja (con MXN y XXX el API lo acepta omitido); asignado, viaja tal cual. Los mismos
escenarios viven en los SDK de .NET, Node.js, PHP y Java.
"""
from decimal import Decimal

import pytest

from fiscalapi import Invoice, InvoicePayment, PaymentComplement

SPEI_DATA = {
    "paymentTypeCode": "01",
    "base64PaymentCertificate": "Y2VydGlmaWNhZG8=",
    "paymentOriginalString": "||1|28122026|28122026|",
    "signatureValue": "c2VsbG8=",
}


def _sent(model):
    return model.model_dump(mode="json", by_alias=True, exclude_none=True)


def _payment(model, **fields):
    extra = {"paid_invoices": []} if model is InvoicePayment else {}
    return model(payment_date="2026-12-28T10:00:00", payment_form_code="03", amount=Decimal("100"), **extra, **fields)


@pytest.mark.parametrize("model", [InvoicePayment, PaymentComplement])
@pytest.mark.parametrize("currency_code", ["MXN", "USD"])
def test_payment_without_exchange_rate_does_not_send_it(model, currency_code):
    payment = _payment(model, currency_code=currency_code)

    assert payment.exchange_rate is None
    assert "exchangeRate" not in _sent(payment)


@pytest.mark.parametrize("model", [InvoicePayment, PaymentComplement])
def test_payment_with_exchange_rate_sends_it_as_is(model):
    payment = _payment(model, currency_code="USD", exchange_rate=Decimal("19.9072"))

    assert Decimal(str(_sent(payment)["exchangeRate"])) == Decimal("19.9072")


def test_invoice_without_exchange_rate_does_not_send_it():
    assert "exchangeRate" not in _sent(Invoice.model_construct(currency_code="USD"))


def test_payment_complement_sends_spei_fields_as_is():
    payment = _payment(
        PaymentComplement,
        currency_code="MXN",
        payment_type_code="01",
        base64_payment_certificate="Y2VydGlmaWNhZG8=",
        payment_original_string="||1|28122026|28122026|",
        signature_value="c2VsbG8=",
    )

    sent = _sent(payment)
    assert {key: sent.get(key) for key in SPEI_DATA} == SPEI_DATA


def test_payment_complement_without_spei_fields_does_not_send_them():
    assert not SPEI_DATA.keys() & _sent(_payment(PaymentComplement, currency_code="MXN")).keys()
