"""Esquema de cobro y plazo de pago de la persona: campos de solo lectura de la respuesta de ``people/{id}``.

El API los asigna, así que el SDK solo los deserializa.
"""
from copy import deepcopy

BASE_URL = "https://sdk-tests.fiscalapi.invalid/api/v4"
PERSON_ID = "4b1c2d3e-0000-4000-8000-000000000002"

CATALOG_TIMESTAMPS = {"createdAt": "2026-01-01T00:00:00Z", "updatedAt": "2026-01-01T00:00:00Z"}

PERSON_RESPONSE = {
    "data": {
        "id": PERSON_ID,
        "legalName": "Persona de Prueba",
        "billingSchemeId": "PayAsYouGo",
        "billingScheme": {"id": "PayAsYouGo", "description": "Pago por uso", **CATALOG_TIMESTAMPS},
        "paymentTermId": "30",
        "paymentTerm": {"id": "30", "description": "30 días", **CATALOG_TIMESTAMPS},
    },
    "succeeded": True,
    "message": "",
    "details": "",
    "httpStatusCode": 200,
}


def person_response_without_payment_term() -> dict:
    response = deepcopy(PERSON_RESPONSE)
    del response["data"]["paymentTermId"]
    del response["data"]["paymentTerm"]
    return response


def test_la_respuesta_trae_el_esquema_de_cobro_y_el_plazo_de_pago(client, fake_api):
    fake_api.respond_with(PERSON_RESPONSE)

    response = client.people.get_by_id(PERSON_ID)

    assert fake_api.requested_urls[-1] == f"{BASE_URL}/people/{PERSON_ID}"
    assert response.data.billing_scheme_id == "PayAsYouGo"
    assert response.data.billing_scheme.id == "PayAsYouGo"
    assert response.data.billing_scheme.description == "Pago por uso"
    assert response.data.payment_term_id == "30"
    assert response.data.payment_term.id == "30"
    assert response.data.payment_term.description == "30 días"


def test_sin_plazo_de_pago_payment_term_queda_en_none(client, fake_api):
    fake_api.respond_with(person_response_without_payment_term())

    response = client.people.get_by_id(PERSON_ID)

    assert response.data.billing_scheme_id == "PayAsYouGo"
    assert response.data.payment_term_id is None
    assert response.data.payment_term is None


def test_plazo_de_pago_null_en_el_json_queda_en_none(client, fake_api):
    response_body = deepcopy(PERSON_RESPONSE)
    response_body["data"]["paymentTermId"] = None
    response_body["data"]["paymentTerm"] = None
    fake_api.respond_with(response_body)

    response = client.people.get_by_id(PERSON_ID)

    assert response.data.payment_term_id is None
    assert response.data.payment_term is None
