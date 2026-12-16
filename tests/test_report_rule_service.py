"""Reglas de reporte y reportes: rutas, métodos y formas de respuesta de la API v4, sin red.
"""
import pytest

from fiscalapi import Report, ReportRule

BASE_URL = "https://sdk-tests.fiscalapi.invalid/api/v4"
RULE_ID = "38b64b6d-1066-4db6-a08e-1e268cbf49c1"

RULE_JSON = {
    "tin": "EKU9003173C9",
    "bandColor": "#E01B84",
    "fontColor": "#FFFFFF",
    "incomeReportId": "SYS-REPORT-0001",
    "creditNoteReportId": "SYS-REPORT-0002",
    "paymentReportId": "SYS-REPORT-0003",
    "payrollReportId": "SYS-REPORT-0004",
    "transportationReportId": "SYS-REPORT-0005",
    "base64Logo": "iVBORw0KGgo=",
    "tenantId": "3f1c2a7e-5b4d-4e6f-9a8b-0c1d2e3f4a5b",
    "id": RULE_ID,
    "createdAt": "2026-12-15T23:51:38.219",
    "updatedAt": "2026-12-15T23:51:38.219",
}


def _envelope(data):
    return {"data": data, "succeeded": True, "message": "", "details": "", "httpStatusCode": 200}


def _new_rule() -> ReportRule:
    return ReportRule(
        tin="EKU9003173C9",
        base64_logo="iVBORw0KGgo=",
        band_color="#E01B84",
        font_color="#FFFFFF",
    )


def test_get_list_pide_la_lista_sin_paginar_y_la_deserializa(client, fake_api):
    fake_api.respond_with(_envelope([RULE_JSON]))

    response = client.report_rules.get_list()

    assert fake_api.requests[0]["method"] == "GET"
    assert fake_api.requests[0]["url"] == f"{BASE_URL}/reportrules"
    assert response.succeeded is True
    assert isinstance(response.data[0], ReportRule)
    assert response.data[0].band_color == "#E01B84"
    assert response.data[0].tenant_id == "3f1c2a7e-5b4d-4e6f-9a8b-0c1d2e3f4a5b"


def test_get_by_id_pide_la_regla_de_la_ruta(client, fake_api):
    fake_api.respond_with(_envelope(RULE_JSON))

    response = client.report_rules.get_by_id(RULE_ID)

    assert fake_api.requests[0]["method"] == "GET"
    assert fake_api.requests[0]["url"] == f"{BASE_URL}/reportrules/{RULE_ID}"
    assert response.data.income_report_id == "SYS-REPORT-0001"
    assert response.data.transportation_report_id == "SYS-REPORT-0005"


def test_create_envia_el_cuerpo_sin_id_y_devuelve_el_id_creado(client, fake_api):
    fake_api.respond_with(_envelope(RULE_ID))

    response = client.report_rules.create(_new_rule())

    request = fake_api.requests[0]
    assert request["method"] == "POST"
    assert request["url"] == f"{BASE_URL}/reportrules"
    assert request["json"] == {
        "tin": "EKU9003173C9",
        "base64Logo": "iVBORw0KGgo=",
        "bandColor": "#E01B84",
        "fontColor": "#FFFFFF",
    }
    assert response.data == RULE_ID


def test_update_usa_el_id_de_la_ruta_en_la_ruta_y_en_el_cuerpo(client, fake_api):
    fake_api.respond_with(_envelope(True))
    rule = _new_rule()
    rule.id = "otro-id-que-no-usa-la-ruta"

    response = client.report_rules.update(RULE_ID, rule)

    request = fake_api.requests[0]
    assert request["method"] == "PUT"
    assert request["url"] == f"{BASE_URL}/reportrules/{RULE_ID}"
    assert request["json"]["id"] == RULE_ID
    assert response.data is True


def test_delete_pide_el_borrado_de_la_ruta(client, fake_api):
    fake_api.respond_with(_envelope(True))

    response = client.report_rules.delete(RULE_ID)

    assert fake_api.requests[0]["method"] == "DELETE"
    assert fake_api.requests[0]["url"] == f"{BASE_URL}/reportrules/{RULE_ID}"
    assert response.data is True


def test_get_by_id_y_delete_escapan_el_id_para_no_salir_de_la_ruta_de_reglas(client, fake_api):
    fake_api.respond_with(_envelope(RULE_JSON))
    client.report_rules.get_by_id("../apikeys/abc")
    fake_api.respond_with(_envelope(True))
    client.report_rules.delete("../apikeys/abc")

    assert [request["url"] for request in fake_api.requests] == [f"{BASE_URL}/reportrules/..%2Fapikeys%2Fabc"] * 2


@pytest.mark.parametrize("report_rule_id", ["", " "])
def test_by_id_calls_rechazan_un_id_vacio_sin_llamar_a_la_api(client, fake_api, report_rule_id):
    for call in (client.report_rules.get_by_id, client.report_rules.delete):
        with pytest.raises(ValueError, match="Se requiere el id de la regla de reporte."):
            call(report_rule_id)
    with pytest.raises(ValueError, match="Se requiere el id de la regla de reporte."):
        client.report_rules.update(report_rule_id, _new_rule())
    assert fake_api.requests == []


def test_create_y_update_rechazan_una_regla_none_sin_llamar_a_la_api(client, fake_api):
    with pytest.raises(ValueError, match="Se requiere la regla de reporte."):
        client.report_rules.create(None)
    with pytest.raises(ValueError, match="Se requiere la regla de reporte."):
        client.report_rules.update(RULE_ID, None)
    assert fake_api.requests == []


def test_el_modelo_no_expone_user_id(client, fake_api):
    assert "user_id" not in ReportRule.model_fields
    fake_api.respond_with(_envelope({**RULE_JSON, "userId": "78d380fd-1b69-4e3c-8bc0-4f57737f7d5f"}))

    response = client.report_rules.get_by_id(RULE_ID)

    assert not hasattr(response.data, "user_id")


def test_reports_list_pide_los_reportes_y_los_deserializa(client, fake_api):
    fake_api.respond_with(_envelope([
        {"description": "Reporte para facturas de ingreso.", "category": "System", "id": "SYS-REPORT-0001",
         "createdAt": "2024-08-10T15:46:30.373", "updatedAt": None},
    ]))

    response = client.reports.get_list()

    assert fake_api.requests[0]["method"] == "GET"
    assert fake_api.requests[0]["url"] == f"{BASE_URL}/reports"
    assert isinstance(response.data[0], Report)
    assert response.data[0].category == "System"
