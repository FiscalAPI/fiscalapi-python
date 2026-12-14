"""
``tenant_id`` (alias ``tenantId``, solo lectura) en factura, producto, impuesto de producto, regla y solicitud de
descarga, y en las personas de una transacción de timbres (``from_person``/``to_person``): el tenant al que pertenece
la fila. Las fixtures son las respuestas reales del API (envoltura incluida),
capturadas del back.
"""

TENANT_ID = "rl-test-be017-tenant0000000000000000"
ROOT_TENANT_ID = "1"


def test_the_invoice_reads_its_tenant_id(client, fake_api, api_json):
    fake_api.respond_with(api_json("invoice-tenant-id.json"))

    response = client.invoices.get_by_id("rl-test-be22-invoice0000000000000000")

    assert response.succeeded is True
    assert response.data.tenant_id == TENANT_ID


def test_the_product_and_each_product_tax_read_their_tenant_id(client, fake_api, api_json):
    fake_api.respond_with(api_json("product-tenant-id.json"))

    response = client.products.get_by_id("rl-test-be22-product0000000000000000")

    assert response.succeeded is True
    assert response.data.tenant_id == TENANT_ID
    assert [tax.tenant_id for tax in response.data.product_taxes] == [TENANT_ID]


def test_the_download_rule_reads_its_tenant_id(client, fake_api, api_json):
    fake_api.respond_with(api_json("download-rule-tenant-id.json"))

    response = client.download_rules.get_by_id("rl-test-be22-downloadrule00000000000")

    assert response.succeeded is True
    assert response.data.tenant_id == TENANT_ID


def test_the_download_request_reads_its_tenant_id(client, fake_api, api_json):
    fake_api.respond_with(api_json("download-request-tenant-id.json"))

    response = client.download_requests.get_by_id("rl-test-be22-downloadrequest00000000")

    assert response.succeeded is True
    assert response.data.tenant_id == TENANT_ID


def test_the_people_of_a_stamp_transaction_read_their_tenant_id(client, fake_api, api_json):
    fake_api.respond_with(api_json("stamp-transaction-tenant-id.json"))

    response = client.stamps.get_by_id("rl-test-be22-stamptransaction0000000")

    assert response.succeeded is True
    assert response.data.from_person.tenant_id == ROOT_TENANT_ID
    assert response.data.to_person.tenant_id == TENANT_ID
