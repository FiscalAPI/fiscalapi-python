"""El impuesto de una factura pagada: la base viaja tal cual y un impuesto exento no lleva tasa."""
from decimal import Decimal

from fiscalapi import PaidInvoiceTax


def _sent(tax):
    return tax.model_dump(mode="json", by_alias=True, exclude_none=True)


def test_exempt_tax_has_no_rate():
    sent = _sent(PaidInvoiceTax(tax_code="002", tax_type_code="Exento", tax_flag_code="T"))

    assert sent == {"taxCode": "002", "taxTypeCode": "Exento", "taxFlagCode": "T"}


def test_base_is_sent_as_given():
    tax = PaidInvoiceTax(
        base=Decimal("794.1638"), tax_code="002", tax_type_code="Tasa", tax_rate=Decimal("0.160000"), tax_flag_code="T"
    )

    assert Decimal(str(_sent(tax)["base"])) == Decimal("794.1638")


def test_base_is_not_sent_when_omitted():
    sent = _sent(PaidInvoiceTax(tax_code="002", tax_type_code="Tasa", tax_rate=Decimal("0.160000"), tax_flag_code="T"))

    assert "base" not in sent
