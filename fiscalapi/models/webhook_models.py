"""Modelos de los eventos de webhook de FiscalAPI: el mismo sobre para todo tipo de evento.

Un ``WebhookEvent`` lo devuelve ``fiscalapi.webhooks.verify`` después de validar la firma de la entrega. Es una
notificación ligera: para el estado autoritativo del recurso (el orden de llegada no está garantizado), consulte
``data.related_object`` con el servicio de su tipo (por ejemplo ``client.invoices.get_by_id``).
"""

import re
from datetime import datetime, timezone
from typing import Final, Optional

from pydantic import BaseModel, ConfigDict, Field, field_validator

# createdAt como lo envía el back: fecha, hora con segundos (fracción opcional) y zona (Z o desfase), en dígitos ASCII.
_ISO_8601_WITH_TIME_AND_ZONE = re.compile(
    r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(\.[0-9]+)?(Z|[+-][0-9]{2}:[0-9]{2})"
)


class WebhookEventTypes:
    """Tipos de evento de webhook, como llegan en ``WebhookEvent.type``.

    Los de un cambio de estado nombran el estado al que llegó el recurso. Son una ayuda para comparar
    (``event.type == WebhookEventTypes.INVOICE_CANCELED``): el catálogo puede crecer y un tipo desconocido se ignora.
    Los ``usage_order.*`` y ``billing_scheme.*`` son de selección explícita: un webhook con ``*`` no los recibe; hay que
    listarlos en sus eventos.
    """

    INVOICE_CANCELLATION_REQUESTED: Final = "invoice.cancellation_requested"
    """La factura pasó de vigente a cancelación en proceso (``V`` → ``C``)."""

    INVOICE_CANCELED: Final = "invoice.canceled"
    """La cancelación en proceso terminó y la factura quedó cancelada (``C`` → ``X``)."""

    INVOICE_CANCELLATION_REJECTED: Final = "invoice.cancellation_rejected"
    """La cancelación en proceso se rechazó y la factura volvió a vigente (``C`` → ``V``)."""

    INVOICE_RECOVERED: Final = "invoice.recovered"
    """Fiscalapi confirmó el timbrado de una factura cuya respuesta pudo no llegar; la factura está vigente (→ ``V``)."""

    DOWNLOAD_REQUEST_COMPLETED: Final = "download_request.completed"
    """La solicitud de descarga masiva terminó con éxito (→ ``3``)."""

    DOWNLOAD_REQUEST_ABANDONED: Final = "download_request.abandoned"
    """La solicitud de descarga masiva se abandonó (→ ``-1``). No implica un error: el motivo está en la solicitud
    (``client.download_requests.get_by_id``)."""

    DOWNLOAD_RULE_SUSPENDED: Final = "download_rule.suspended"
    """La regla de descarga masiva quedó suspendida (``2`` → ``4``)."""

    CREDIT_BALANCE_LOW: Final = "credit_balance.low"
    """El saldo de un tipo de crédito bajó al nivel ``low``; el tipo está en ``data.credit_type``."""

    CREDIT_BALANCE_CRITICAL: Final = "credit_balance.critical"
    """El saldo de un tipo de crédito llegó al nivel ``critical``; el tipo está en ``data.credit_type``."""

    CREDIT_BALANCE_DEPLETED: Final = "credit_balance.depleted"
    """El saldo de un tipo de crédito se agotó (``depleted``); el tipo está en ``data.credit_type``."""

    USAGE_ORDER_OPEN: Final = "usage_order.open"
    """La orden de pago por uso quedó abierta (``open``): nació con cargo o una reversa de su pago la reabrió. El
    recurso es la orden (``usage_order``). De selección explícita."""

    USAGE_ORDER_PAID: Final = "usage_order.paid"
    """La orden de pago por uso se pagó (``paid``); ``data.reason`` dice la vía: ``automaticCharge`` o ``checkout``.
    De selección explícita."""

    USAGE_ORDER_WAIVED: Final = "usage_order.waived"
    """FiscalAPI condonó la orden de pago por uso (``waived``). De selección explícita."""

    USAGE_ORDER_UNCOLLECTIBLE: Final = "usage_order.uncollectible"
    """Una disputa perdida dejó la orden de pago por uso sin pagar (``uncollectible``). De selección explícita."""

    BILLING_SCHEME_PAY_AS_YOU_GO: Final = "billing_scheme.pay_as_you_go"
    """El tenant pasó al esquema de pago por uso (``PayAsYouGo``); ``data.reason`` es ``accepted`` o ``restored``. El
    recurso es el owner del tenant (``person``). De selección explícita."""

    BILLING_SCHEME_PREPAID: Final = "billing_scheme.prepaid"
    """El tenant pasó a prepago (``Prepaid``); ``data.reason`` es ``overdue``, ``uncollectible`` o ``ended``. El
    recurso es el owner del tenant (``person``). De selección explícita."""

    WEBHOOK_TEST: Final = "webhook.test"
    """Prueba de un webhook: no se suscribe; llega solo al pulsar "Enviar prueba"
    (``POST /api/v4/webhooks/{id}/test``), y solo a ese webhook. Su ``related_object`` es el webhook mismo
    (``type`` ``webhook``, ``url`` ``/api/v4/webhooks/{id}``), sin persona ni estados."""


class WebhookRelatedObject(BaseModel):
    """El recurso al que se refiere un ``WebhookEvent``."""

    id: Optional[str] = Field(default=None, alias="id", description="Id del recurso: el que reciben los get_by_id de los servicios del SDK.")
    type: Optional[str] = Field(default=None, alias="type", description="Tipo de recurso: invoice, download_request, download_rule, person, usage_order (url /api/v4/pay-as-you-go/orders/{id}) o webhook (el de WebhookEventTypes.WEBHOOK_TEST); el conjunto puede crecer.")
    url: Optional[str] = Field(default=None, alias="url", description="Ruta relativa del GET v4 del recurso (por ejemplo /api/v4/invoices/{id}), sin host: el mismo evento es idéntico en pruebas y en producción. Para leer el recurso use su servicio con id.")

    model_config = ConfigDict(populate_by_name=True)


class WebhookEventData(BaseModel):
    """Datos de un ``WebhookEvent``."""

    related_object: Optional[WebhookRelatedObject] = Field(default=None, alias="relatedObject", description="El recurso que cambió de estado.")
    status: Optional[str] = Field(default=None, alias="status", description="Estado al que llegó el recurso, con los códigos públicos de la API v4 (factura V, C, X; solicitud de descarga 1, 2, 3, -1; regla de descarga 1..4, -1); en usage_order.*, el estado de la orden: open, paid, waived o uncollectible; en billing_scheme.*, el esquema de cobro: Prepaid o PayAsYouGo; None si el tipo de evento no lo lleva.")
    previous_status: Optional[str] = Field(default=None, alias="previousStatus", description="Estado del que salió el recurso, con los mismos códigos que status; None si no aplica.")
    reason: Optional[str] = Field(default=None, alias="reason", description="Motivo de la transición. Todo evento lo trae; es None salvo en invoice.cancellation_rejected, donde dice por qué no procedió la cancelación (rejectedByRecipient, expired, notRequested o notCancelable); en usage_order.paid, donde dice la vía del pago (automaticCharge o checkout), y en billing_scheme.*, donde dice por qué cambió el esquema de cobro (accepted, restored, overdue, uncollectible o ended). Es texto libre: pueden aparecer valores nuevos.")
    credit_type: Optional[str] = Field(default=None, alias="creditType", description="Código del tipo de crédito (stamp, validation, ticket) en los eventos credit_balance.*; None en los demás.")

    model_config = ConfigDict(populate_by_name=True)


class WebhookEvent(BaseModel):
    """Un evento de webhook de FiscalAPI: el mismo sobre para todo tipo de evento, sin clases por tipo.

    Lo devuelve ``fiscalapi.webhooks.verify``. Los campos que esta versión del SDK no conoce se ignoran sin error.
    """

    id: Optional[str] = Field(default=None, alias="id", description="Id del evento; es también el header webhook-id y no cambia entre reintentos: úselo para descartar entregas repetidas.")
    type: Optional[str] = Field(default=None, alias="type", description="Tipo de evento (ver WebhookEventTypes). Es texto y no un enum: un tipo que esta versión del SDK no conoce llega tal cual, sin error, y se ignora.")
    created_at: Optional[datetime] = Field(default=None, alias="createdAt", description="Momento del cambio de estado, en UTC (tzinfo timezone.utc), al segundo. Llega como ISO 8601 con fecha, hora y zona; otro formato rechaza la entrega.")
    person_id: Optional[str] = Field(default=None, alias="personId", description="Persona del tenant dueña del recurso; None si el recurso no tiene una (factura emitida por valores).")
    data: Optional[WebhookEventData] = Field(default=None, alias="data", description="El recurso que cambió y sus estados.")

    model_config = ConfigDict(populate_by_name=True)

    @field_validator("created_at", mode="before")
    @classmethod
    def _iso_8601_with_time_and_zone(cls, value: object) -> object:
        # Estricto, como el back lo envía: un epoch, una fecha sin hora o una hora sin zona no son un createdAt. En
        # código, un datetime con zona también se acepta.
        if value is None or (isinstance(value, datetime) and value.tzinfo is not None):
            return value
        if isinstance(value, str) and _ISO_8601_WITH_TIME_AND_ZONE.fullmatch(value):
            return value
        raise ValueError("createdAt debe ser ISO 8601 con fecha, hora y zona, por ejemplo 2026-10-12T18:47:53Z.")

    @field_validator("created_at")
    @classmethod
    def _in_utc(cls, value: Optional[datetime]) -> Optional[datetime]:
        # El back envía UTC con Z; un valor con otro desfase se convierte.
        return None if value is None else value.astimezone(timezone.utc)
