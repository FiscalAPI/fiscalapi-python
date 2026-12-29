# FiscalAPI SDK para Python

[![PyPI version](https://badge.fury.io/py/fiscalapi.svg?cachebuster=1)](https://badge.fury.io/py/fiscalapi)
[![License: MPL-2.0](https://img.shields.io/badge/License-MPL_2.0-blue.svg)](https://github.com/FiscalAPI/fiscalapi-python/blob/main/LICENSE.txt)

**SDK oficial de https://fiscalapi.com para Python**, la API de facturación CFDI y otros servicios fiscales en México. Simplifica la integración con los servicios de facturación electrónica, eliminando las complejidades del SAT y facilitando la generación de facturas, notas de crédito, complementos de pago, nómina, carta porte, y más. ¡Facturar sin dolor ahora es posible!


## 📋 Facturación CFDI 4.0
- **Soporte completo para CFDI 4.0** con todas las especificaciones oficiales
- **Timbrado de facturas de ingreso** con validación automática
- **Timbrado de notas de crédito** (facturas de egreso)
- **Timbrado de complementos de pago** en MXN, USD y EUR
- **Timbrado de facturas de nómina** 
- **Timbrado de facturas de carta porte** 
- **Timbrado de facturas de comercio exterior** 
- **Consulta del estatus de facturas** en el SAT en tiempo real
- **Cancelación de facturas**
- **Generación de archivos PDF** de las facturas con formato profesional
- **Personalización de logos y colores** en los PDF generados
- **Envío de facturas por correo electrónico** automatizado
- **Descarga de archivos XML** con estructura completa
- **Almacenamiento y recuperación** de facturas por 5 años
- Dos [modos de operación](https://docs.fiscalapi.com/modes-of-operation): **Por valores** o **Por referencias**
- [Ejemplos en Python](https://github.com/FiscalAPI/fiscalapi-samples-python)
  
## 📥 Descarga Masiva
- **Acceso a catálogos de descarga masiva** del SAT
- **Descarga de CFDI y Metadatos** en lotes grandes
- **Descarga masiva XML** con filtros personalizados
- **Reglas de descarga automática por RFC** 
- **Solicitudes de descarga** via API y Dashboard.
- **Automatización de solicitudes de descarga**

## 👥 Gestión de Personas
- **Administración de personas** (emisores, receptores, clientes, usuarios, etc.)
- **Gestión de certificados CSD y FIEL** (subir archivos .cer y .key a FiscalAPI)
- **Configuración de datos fiscales** (RFC, domicilio fiscal, régimen fiscal)
- **Datos de empleado** (agrega/actualiza/elimina datos de empleado a una persona. CFDI Nómina)
- **Datos de empleador** (agrega/actualiza/elimina datos de empleador a una persona. CFDI Nómina)
- **Firma de carta manifiesto** (firma el manifiesto de una persona con su e.firma/FIEL)

## 🛍️ Gestión de Productos/Servicios
- **Gestión de productos y servicios** con catálogo personalizable
- **Administración de impuestos aplicables** (IVA, ISR, IEPS)

## 📚 Consulta de Catálogos SAT
- **Consulta en catálogos oficiales del SAT** actualizados
- **Consulta en catálogos oficiales de Descarga masiva del SAT** actualizados
- **Búsqueda de información** en catálogos del SAT con filtros avanzados
- **Acceso y búsqueda** en catálogos completos

## 🎫 Gestión de Timbres, Créditos de Validación y Créditos de Ticket
- **Gestión de folios fiscales**: compra timbres a FiscalAPI y transfiere/retira a las personas de tu organización según tus reglas de negocio
- **Listar transacciones** del ledger con paginación
- **Consultar transacciones** por ID
- **Transferir timbres** entre personas
- **Retirar timbres** de una persona
- **Transferir y retirar créditos de validación SAT** con `credit_type=CreditType.VALIDATION`
- **Transferir y retirar créditos de ticket** con `credit_type=CreditType.TICKET`; su saldo se lee en `balances` de la persona

## 🛡️ Validaciones SAT
- **Estructura del XML** contra el Anexo 20 y los complementos declarados
- **Vigencia del certificado** del emisor a la fecha de emisión
- **Sello del CFDI** y **sello del SAT** en el Timbre Fiscal Digital
- **Estatus del comprobante** en el SAT (vigente, cancelado, no encontrado)
- **Listas negras del artículo 69-B y 69-B Bis** del CFF, por CFDI o por RFC
- **Catálogo de tipos de validación** y de los estatus que cada uno puede tomar

## 📖 Recursos Adicionales
- **Cientos de ejemplos de código** disponibles en múltiples lenguajes de programación
- Documentación completa con guías paso a paso
- Ejemplos prácticos para casos de uso comunes
- Soporte técnico especializado
- Actualizaciones regulares conforme a cambios del SAT

## 📦 Instalación

Requiere **Python 3.10 o superior**.

**pip**:
```bash
pip install fiscalapi
```

**poetry**:
```bash
poetry add fiscalapi
```

## ⚙️ Configuración

### Configuración Básica

1. **Crea un objeto de configuración** con [tus credenciales](https://docs.fiscalapi.com/credentials-info):
```python
from fiscalapi import FiscalApiSettings

settings = FiscalApiSettings(
    api_url="https://test.fiscalapi.com",  # https://live.fiscalapi.com (producción)
    api_key="<API_KEY>",
    tenant="<TENANT_KEY>"
)
```

2. **Crea la instancia del cliente**:
```python
from fiscalapi import FiscalApiClient

client = FiscalApiClient(settings=settings)

# Opcional: valida la credencial. Responde la persona de la API key, su tenant, el ambiente, sus features y saldos
# (401 si la API key o el tenant no son válidos)
me = client.me.get()
```

## 🔄 Modos de Operación

FiscalAPI admite dos [modos de operación](https://docs.fiscalapi.com/modes-of-operation):

- **Por Referencias**: Envía solo IDs de objetos previamente creados en el dashboard de FiscalAPI.  
  Ideal para integraciones ligeras.

- **Por Valores**: Envía todos los campos requeridos en cada petición, con mayor control sobre los datos.  
  No se requiere configuración previa en el dashboard.

## 📝 Ejemplos de Uso

### 1. Crear una Persona (Emisor o Receptor)

```python
from fiscalapi import Person

person = Person(
    legal_name="Empresa Python SA de CV",
    email="mail7@gmail.com",
    password="TestPassword1234!"
)

api_response = client.people.create(person)
```

### 2. Subir Certificados CSD

[Descarga certificados de prueba](https://docs.fiscalapi.com/tax-files-info)

```python
from fiscalapi import TaxFile

# Subir certificado (CER)
certificado_csd = TaxFile(
    person_id="3f3478b4-60fd-459e-8bfc-f8239fc96257",
    tin="FUNK671228PH6",  # RFC de la persona (opcional)
    base64_file="MIIFgDCCA2igAwIBAgIUMzAwMDEwMDAwMDA1MDAwMDM0NDYwDQYJKo...",
    file_type=0,  # 0 para certificado, 1 para llave privada
    password="12345678a"    
)

# Subir llave privada (KEY)
clave_privada_csd = TaxFile(
    person_id="3f3478b4-60fd-459e-8bfc-f8239fc96257",
    tin="FUNK671228PH6",  # RFC de la persona (opcional)
    base64_file="MIIFDjBABgkqhkiG9w0BBQ0wMzAbBgkqhkiG9w0BBQwwDgQIAg...",
    file_type=1,
    password="12345678a"
)

api_response_cer = client.tax_files.create(certificado_csd)
api_response_key = client.tax_files.create(clave_privada_csd)
```

### 3. Crear un Producto o Servicio

```python
from fiscalapi import Product

product = Product(
    description="Producto python sin impuestos",
    unit_price=Decimal("100.00")
)

api_response = client.products.create(product)
```

### 4. Actualizar Impuestos de un Producto

```python
from fiscalapi import Product, ProductTax

product = Product(
    id="f4bf4df3-5a91-4a30-b137-52cb517d13c4",
    description="Producto python sin impuestos",
    unit_price=Decimal("100.00"),
    product_taxes=[
        ProductTax(
            rate=Decimal("0.160000"),
            taxId="002",
            taxFlagId="T",
            taxTypeId="Tasa"
        ),
        ProductTax(
            rate=Decimal("0.106667"),
            taxId="002",
            taxFlagId="R",
            taxTypeId="Tasa"
        ),
        ProductTax(
            rate=Decimal("0.100000"),
            taxId="001",
            taxFlagId="R",
            taxTypeId="Tasa"
        )
    ]
)

api_response = client.products.update(product)
```

### 5. Crear una Factura de Ingreso (Por Referencias)

```python
from datetime import datetime
from decimal import Decimal
from fiscalapi import Invoice, InvoiceIssuer, InvoiceItem, InvoiceRecipient

invoice = Invoice(
    version_code="4.0",
    series="F",
    date=datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
    payment_form_code="01",
    payment_conditions="Contado",
    currency_code="MXN",
    type_code="I",
    expedition_zip_code="42501",
    payment_method_code="PUE",
    exchange_rate=1,
    export_code="01",
    issuer=InvoiceIssuer(
        id="3f3478b4-60fd-459e-8bfc-f8239fc96257"
    ),
    recipient=InvoiceRecipient(
        id="96b46762-d246-4a67-a562-510a25dbafa9"
    ),
    items=[
        InvoiceItem(
            id="114a4be5-fb65-40b2-a762-ff0c55c6ebfa",
            quantity=Decimal("1.5"),
            discount=Decimal("255.85")
        )
    ]
)

api_response = client.invoices.create(invoice)
```

Para reintentar la creación sin duplicar la factura, pasa una `idempotency_key` propia (hasta 64 caracteres). El SDK la envía como header `Idempotency-Key`; repetir la misma llave de idempotencia con la misma factura en 24 h devuelve la respuesta original. Si un 500 dice que no se recibió a tiempo la confirmación del timbrado, repite la misma petición con la misma llave cada minuto: responde 409 durante la verificación y después la factura, o la emite de nuevo si no se timbró. No uses una llave nueva. Ejemplo:

```python
api_response = client.invoices.create(invoice, idempotency_key="550e8400-e29b-41d4-a716-446655440000")
```

Para listar facturas con filtros pasa un `InvoiceListFilters` en `filters`; los filtros en `None` no se envían. `people.get_list` y `products.get_list` buscan con `search` (`PersonListFilters` y `ProductListFilters`).

```python
from datetime import date
from fiscalapi import InvoiceListFilters, InvoiceListOrder

# Facturas vigentes de un receptor en septiembre, las más recientes primero
invoices = client.invoices.get_list(filters=InvoiceListFilters(
    recipient_tin="<rfc_receptor>",
    status_id="V",
    from_=date(2026, 9, 1),
    to=date(2026, 9, 30),
    order=InvoiceListOrder.DESC,
    page_size=50
))
```

### 6. Crear la Misma Factura de Ingreso (Por Valores)

```python
from fiscalapi import Invoice, InvoiceIssuer, InvoiceItem, InvoiceRecipient, ItemTax, TaxCredential

invoice = Invoice(
    version_code="4.0",
    series="F",
    date=datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
    payment_form_code="01",
    currency_code="MXN",
    type_code="I",
    expedition_zip_code="42501",
    payment_method_code="PUE",
    exchange_rate=1,
    export_code="01",
    issuer=InvoiceIssuer(
        tin="FUNK671228PH6",
        legal_name="KARLA FUENTE NOLASCO",
        tax_regime_code="621",
        tax_credentials=[
            TaxCredential(
                base64_file="MIIFgDCCA2igAwIBAgIUMzAwMDEwMDAwMDA1MDAwMDM0NDYwDQYJKo...",
                file_type=0,
                password="12345678a"
            ),
            TaxCredential(
                base64_file="MIIFDjBABgkqhkiG9w0BBQ0wMzAbBgkqhkiG9w0BBQwwDgQIAg...",
                file_type=1,
                password="12345678a"
            )
        ]
    ),
    recipient=InvoiceRecipient(
        tin="EKU9003173C9",
        legal_name="ESCUELA KEMPER URGATE",
        zip_code="42501",
        tax_regime_code="601",
        cfdi_use_code="G01",
        email="mail@domain.com"
    ),
    items=[
        InvoiceItem(
            item_code="84111506",
            quantity=Decimal("9.5"),
            unit_of_measurement_code="E48",
            description="Invoicing software as a service",
            unit_price=Decimal("3587.75"),
            tax_object_code="02",
            item_sku="7506022301697",
            discount=Decimal("255.85"),
            item_taxes=[
                ItemTax(
                    tax_code="002",
                    tax_type_code="Tasa",
                    tax_rate=Decimal("0.160000"),
                    tax_flag_code="T"
                )
            ]
        )
    ]
)

api_response = client.invoices.create(invoice)
```

### 7. Búsqueda en Catálogos del SAT

```python
# Visite https://docs.fiscalapi.com/catalogs
# Buscar registros que contengan 'Tarjeta' en el catalogo oficial Formas de pago 'SatPaymentForms' (página 1, tamaño página 10)
api_response = client.catalogs.search_catalog("SatPaymentForms", "Tarjeta", 1, 10)

if api_response.succeeded:
    for item in api_response.data.items:
        print(f"Unidad: {item.description}")
else:
    print(api_response.message)
```

### 8. Validaciones SAT

Cada tipo de validación solicitado consume un crédito de validación. El cobro es todo o nada: si el saldo no alcanza para todos, no se ejecuta ninguno y la API responde 403.

```python
import base64
from pathlib import Path
from fiscalapi import SatValidationRequest, SatValidationTypeIds

# Validar un CFDI timbrado: con xml puedes solicitar cualquier tipo de validación
request = SatValidationRequest(
    xml=base64.b64encode(Path("factura.xml").read_bytes()).decode("ascii"),
    validation_types=[
        SatValidationTypeIds.XML_STRUCTURE,
        SatValidationTypeIds.CFDI_SELLO,
        SatValidationTypeIds.CFDI_STATUS,
        SatValidationTypeIds.BLACKLIST_69B,
    ]
)

api_response = client.sat_validations.validate(request)

if api_response.succeeded:
    for result in api_response.data:
        veredicto = "PASSED" if result.passed else "FAILED"
        print(f"[{veredicto}] {result.type.id.value} -> {result.status.id.value}")
        if result.status.details:
            print(f"          {result.status.details}")
else:
    print(api_response.details)
```

Para consultar únicamente listas negras basta el RFC, sin enviar el CFDI:

```python
request = SatValidationRequest(
    tin="FUNK671228PH6",
    validation_types=[
        SatValidationTypeIds.BLACKLIST_69B,
        SatValidationTypeIds.BLACKLIST_69B_BIS,
    ]
)

api_response = client.sat_validations.validate(request)
```

Envía `xml` o `tin`, nunca ambos y nunca ninguno: con `tin` solo se pueden solicitar listas negras.

El catálogo de tipos y los estatus que cada tipo puede tomar se consultan sin consumir créditos:

```python
api_response = client.sat_validations.get_types()
api_response = client.sat_validations.get_type_by_id(SatValidationTypeIds.CFDI_STATUS)
api_response = client.sat_validations.get_statuses(SatValidationTypeIds.CFDI_STATUS)
```

### 9. Transferir Créditos de Validación

Los saldos nunca se mezclan: `CreditType.STAMP` mueve timbres (`available_balance`) y `CreditType.VALIDATION` mueve créditos de validación (`available_validation_balance`).

```python
from fiscalapi import CreditType, StampTransactionParams

params = StampTransactionParams(
    from_person_id="3f3478b4-60fd-459e-8bfc-f8239fc96257",
    to_person_id="96b46762-d246-4a67-a562-510a25dbafa9",
    amount=10,
    comments="Asignación de créditos de validación",
    credit_type=CreditType.VALIDATION
)

api_response = client.stamps.transfer_stamps(params)
```

Los créditos de ticket se transfieren igual, con `credit_type=CreditType.TICKET`, y su saldo se lee en `balances` de la persona (un tipo ausente tiene saldo 0):

```python
from fiscalapi import CreditType, StampTransactionParams

params = StampTransactionParams(
    from_person_id="3f3478b4-60fd-459e-8bfc-f8239fc96257",
    to_person_id="96b46762-d246-4a67-a562-510a25dbafa9",
    amount=100,
    comments="Asignación de créditos de ticket",
    credit_type=CreditType.TICKET
)

api_response = client.stamps.transfer_stamps(params)

person = client.people.get_by_id("96b46762-d246-4a67-a562-510a25dbafa9").data
ticket_balance = next((b.available for b in person.balances or [] if b.credit_type == CreditType.TICKET), 0)
```

### 10. Factura de Comercio Exterior

El complemento se envía en `Invoice.complement.comercio_exterior`. Puede combinarse con carta porte en el mismo comprobante.

> **Escala decimal:** el SAT valida la cantidad de decimales de varios campos. Construye siempre los montos con `Decimal("...")` a partir de una cadena con la escala exacta (`Decimal("0.160000")`, no `Decimal(0.16)`): el SDK preserva los ceros finales al serializar. Una escala incorrecta produce rechazos `CFDI40179` (en `taxRate`) o `CCE122` (en `valorDolares`).

> **Tipo de cambio:** `tipo_cambio_usd` debe ser el publicado en el DOF para la fecha de emisión, y la fecha del comprobante no puede exceder 72 horas al momento del timbrado. Si no coinciden, el PAC responde `CCE121` e indica el valor esperado. Con `currency_code="USD"`, `exchange_rate` es obligatorio y lleva el mismo valor.

```python
from datetime import datetime
from decimal import Decimal

from fiscalapi.models import (
    Invoice, InvoiceIssuer, InvoiceRecipient, InvoiceItem, ItemTax,
    InvoiceComplement, TaxCredential,
    ComercioExteriorComplement, ComercioExteriorEmisor, ComercioExteriorEmisorDomicilio,
    ComercioExteriorReceptor, ComercioExteriorReceptorDomicilio, ComercioExteriorMercancia,
)

invoice = Invoice(
    version_code="4.0",
    payment_form_code="99",
    payment_method_code="PPD",
    currency_code="USD",
    exchange_rate=Decimal("19.9072"),
    type_code="I",
    expedition_zip_code="42501",
    series="CCE",
    date=datetime.now().replace(microsecond=0),
    export_code="02",
    issuer=InvoiceIssuer(
        tin="EKU9003173C9",
        legal_name="ESCUELA KEMPER URGATE",
        tax_regime_code="601",
        tax_credentials=[
            TaxCredential(base64_file="<CER_BASE64>", file_type=0, password="<CSD_PASSWORD>"),
            TaxCredential(base64_file="<KEY_BASE64>", file_type=1, password="<CSD_PASSWORD>"),
        ],
    ),
    # Receptor extranjero: country_id (ResidenciaFiscal) es obligatorio si se envía foreign_tin.
    recipient=InvoiceRecipient(
        tin="XEXX010101000",
        legal_name="U.S. 0026 SW",
        zip_code="42501",
        tax_regime_code="616",
        cfdi_use_code="S01",
        country_id="USA",
        foreign_tin="123456789",
    ),
    items=[
        InvoiceItem(
            item_code="50211503",
            item_sku="131494-1055",  # debe coincidir con mercancia.no_identificacion
            quantity=Decimal("2"),
            unit_of_measurement_code="H87",
            description="Cigarros",
            unit_price=Decimal("200.00"),
            discount=Decimal("0"),
            tax_object_code="02",
            item_taxes=[
                ItemTax(tax_code="002", tax_type_code="Tasa", tax_rate=Decimal("0.160000"), tax_flag_code="T"),
            ],
        ),
    ],
    complement=InvoiceComplement(
        comercio_exterior=ComercioExteriorComplement(
            clave_de_pedimento_id="A1",
            certificado_origen=0,  # 0 = no funge como certificado de origen, 1 = sí
            incoterm_id="FOB",
            tipo_cambio_usd=Decimal("19.9072"),
            # Domicilio del emisor: campos de catálogo SAT, con sufijo Id.
            emisor=ComercioExteriorEmisor(
                domicilio=ComercioExteriorEmisorDomicilio(
                    calle="CALLE DEL PAPEL",
                    colonia_id="0214",
                    localidad_id="01",
                    municipio_id="014",
                    estado_id="QUE",
                    pais_id="MEX",
                    codigo_postal_id="76199",
                ),
            ),
            # Domicilio del receptor: texto libre, sin sufijo Id (salvo pais_id).
            receptor=ComercioExteriorReceptor(
                num_reg_id_trib="123456789",
                domicilio=ComercioExteriorReceptorDomicilio(
                    calle="ST. A",
                    estado="TX",
                    pais_id="USA",
                    codigo_postal="00000",
                ),
            ),
            mercancias=[
                ComercioExteriorMercancia(
                    no_identificacion="131494-1055",
                    fraccion_arancelaria_id="2402200100",
                    cantidad_aduana=Decimal("117.64"),
                    unidad_aduana_id="01",
                    valor_unitario_aduana=Decimal("3.40"),
                    valor_dolares=Decimal("400.00"),
                ),
            ],
        ),
    ),
)

api_response = client.invoices.create(invoice)
```

### 11. Firmar Carta Manifiesto

Firma la carta manifiesto de una persona y devuelve el PDF resultante en base64.

Requiere la **e.firma (FIEL)** del contribuyente, no el CSD de timbrado, y que exista una persona con ese RFC en el tenant.

```python
from fiscalapi.models import SignManifestRequest

request = SignManifestRequest(
    base64_cer="<FIEL_CER_BASE64>",
    base64_key="<FIEL_KEY_BASE64>",
    password="<FIEL_PASSWORD>",
)

api_response = client.manifests.sign(request)

if api_response.succeeded:
    print(api_response.data.file_name)       # EKU9003173C9.pdf
    print(api_response.data.file_extension)  # .pdf
    print(api_response.data.base64_file)     # PDF firmado en base64
```

Tras una firma exitosa, todas las personas del tenant con el RFC del certificado quedan con `manifest_status_id` en `Signed`; `client.people.get_by_id(...)` lo refleja.

Para reintentar la firma sin firmar dos veces, pasa una `idempotency_key` propia (hasta 64 caracteres). El SDK la envía como header `Idempotency-Key`; repetir la misma llave de idempotencia con la misma petición en 24 h devuelve la respuesta original, también si fue un error. Para reenviar después de un error, usa una llave nueva:

```python
api_response = client.manifests.sign(request, idempotency_key="550e8400-e29b-41d4-a716-446655440000")
```

### 12. Recibir webhooks

FiscalAPI firma cada entrega con [Standard Webhooks](https://www.standardwebhooks.com) y el secreto `whsec_…` de su webhook. `webhooks.verify` comprueba la firma (en tiempo constante) y que `webhook-timestamp` no difiera más de 5 minutos del reloj del receptor, y devuelve el `WebhookEvent`. La firma es la única prueba de que la entrega viene de FiscalAPI.

**Verifique el cuerpo crudo**: pase los bytes tal como llegaron (`request.get_data()` en Flask, `request.body` en Django, `await request.body()` en FastAPI), antes de deserializarlos. Un cuerpo deserializado y vuelto a serializar (por ejemplo, `json.dumps(request.json)`) cambia sus bytes y la firma deja de coincidir.

```python
import os
import queue
import threading

from flask import Flask, request

from fiscalapi import FiscalApiClient, FiscalApiSettings, WebhookEventTypes, WebhookVerificationException, webhooks

app = Flask(__name__)
client = FiscalApiClient(settings=FiscalApiSettings(api_url="...", api_key="...", tenant="..."))
webhook_secret = os.environ["FISCALAPI_WEBHOOK_SECRET"]  # whsec_… del webhook, desde su configuración segura

# La cola en memoria es ilustrativa: en producción use una cola durable (Celery, RQ, SQS…).
events = queue.Queue()


@app.post("/webhooks/fiscalapi")
def receive_fiscalapi_webhook():
    try:
        event = webhooks.verify(request.headers, request.get_data(), webhook_secret)
    except WebhookVerificationException:
        return "", 400  # firma inválida, header faltante o timestamp fuera de tolerancia

    # Responda 2xx rápido y procese después: FiscalAPI corta cada intento a los 15 s y lo reintenta.
    events.put(event)
    return "", 200


def process_events():
    while True:
        event = events.get()
        # La entrega es al menos una vez: event.id (el header webhook-id) se repite en cada reintento; descarte los ya
        # procesados. El orden de llegada no está garantizado: el estado autoritativo se lee del recurso.
        if event.type == WebhookEventTypes.INVOICE_CANCELED:
            invoice = client.invoices.get_by_id(event.data.related_object.id)
        elif event.type == WebhookEventTypes.DOWNLOAD_REQUEST_COMPLETED:
            download_request = client.download_requests.get_by_id(event.data.related_object.id)
        # Un tipo que no conoce se ignora: el catálogo puede crecer.


threading.Thread(target=process_events, daemon=True).start()
```

- `WebhookEvent` es el mismo sobre para todo evento: `id`, `type` (texto; compárelo con las constantes de `WebhookEventTypes`), `created_at` (`datetime` en UTC), `person_id` (`None` si el recurso no tiene persona) y `data` con `related_object` (`id`, `type`, `url`), `status`, `previous_status`, `reason` (por qué no procedió la cancelación en `invoice.cancellation_rejected`, la vía del pago en `usage_order.paid` y por qué cambió el esquema de cobro en `billing_scheme.*`; `None` en los demás) y `credit_type` (`stamp`, `validation` o `ticket` en los eventos `credit_balance.*`; `None` en los demás).
- Los eventos del pago por uso (`usage_order.*`, cuyo `related_object` es la orden con `url` `/api/v4/pay-as-you-go/orders/{id}`, y `billing_scheme.*`, cuyo `related_object` es la persona owner del tenant) son de selección explícita: un webhook suscrito a `*` no los recibe; hay que listarlos en sus eventos.
- `related_object.url` es la ruta relativa del GET v4 del recurso (`/api/v4/invoices/{id}`); para leerlo, use el servicio de su tipo con `related_object.id`. La orden de pago por uso (`usage_order`) no tiene servicio en el SDK: lea su `url` con una API key con el permiso `Billing.Read`.
- El botón "Enviar prueba" del webhook (`POST /api/v4/webhooks/{id}/test`) envía `WebhookEventTypes.WEBHOOK_TEST` (`webhook.test`), cuyo `related_object` es el webhook mismo (`type` `webhook`, `url` `/api/v4/webhooks/{id}`), sin persona ni estados; no se suscribe.
- Durante una rotación del secreto, FiscalAPI firma con el nuevo y con el anterior por 24 h: pase ambos, `webhooks.verify(request.headers, body, [secreto_nuevo, secreto_anterior])`.
- La tolerancia es configurable (`webhooks.verify(request.headers, body, secreto, timedelta(minutes=2))`); el valor por omisión es `webhooks.DEFAULT_TOLERANCE`.
- Un secreto mal copiado (no es base64), una lista de secretos vacía o una tolerancia negativa lanzan `ValueError`, y un argumento `None` lanza `TypeError`, con la posición del secreto (nunca su valor): es un error de configuración, no de la entrega.

## 📋 Operaciones Principales

- **Facturas (CFDI)**
  Crear facturas de ingreso, notas de crédito, complementos de pago, cancelaciones, generación de PDF/XML.
- **Personas (Clientes/Emisores)**
  Alta y administración de personas, gestión de certificados (CSD).
- **Productos y Servicios**
  Administración de catálogos de productos, búsqueda en catálogos SAT.
- **Timbres, créditos de validación y créditos de ticket**
  Listar transacciones, transferir y retirar timbres, créditos de validación o créditos de ticket entre personas.
- **Validaciones SAT**
  Validar estructura, certificado, sellos, estatus en el SAT y listas negras 69-B de un CFDI o un RFC.
- **Carta manifiesto**
  Firmar la carta manifiesto de una persona con su e.firma (FIEL) y obtener el PDF resultante.
- **Tickets (Auto CFDI)**
  Ingerir ventas pagadas del punto de venta con Idempotency-Key opcional, consultarlas con filtros, reimprimir su código y cancelarlas.
- **Webhooks**
  Verificación de la firma Standard Webhooks de las entregas y lectura del evento (`webhooks.verify`, `WebhookEvent`).

## 📂 Más Ejemplos

- [Gestión de Timbres](examples/ejemplos-timbres.py)
- [Validaciones SAT](examples/ejemplos-validaciones-sat.py)
- [Tickets de Auto CFDI](examples/ejemplos-tickets.py)
- [Complementos de Pago](examples/ejemplos-facturas-de-complemento-pago.py)
- [Facturas de Nómina](examples/ejemplos-facturas-de-nomina.py)
- [Impuestos Locales (Por Valores)](examples/ejemplos-factura-impuestos-locales-valores.py)
- [Impuestos Locales (Por Referencias)](examples/ejemplos-factura-impuestos-locales-referencias.py)
- [Comercio Exterior (Por Valores)](examples/ejemplos-factura-comercio-exterior-valores.py)
- [Comercio Exterior (Por Referencias)](examples/ejemplos-factura-comercio-exterior-referencias.py)
- [Carta Porte (Por Valores)](examples/ejemplos-factura-carta-porte-valores.py)
- [Carta Porte (Por Referencias)](examples/ejemplos-factura-carta-porte-referencias.py)
- [Firma de Cartas Manifiesto](examples/ejemplos-firma-manifiestos.py)

## 🤝 Contribuir

1. Haz un fork del repositorio.
2. Crea una rama para tu feature: `git checkout -b feature/AmazingFeature`
3. Realiza commits de tus cambios: `git commit -m 'Add some AmazingFeature'`
4. Sube tu rama: `git push origin feature/AmazingFeature`
5. Abre un Pull Request en GitHub.

## 🐛 Reportar Problemas

1. Asegúrate de usar la última versión del SDK.
2. Verifica si el problema ya fue reportado.
3. Proporciona un ejemplo mínimo reproducible.
4. Incluye los mensajes de error completos.

## 📄 Licencia

Este proyecto está licenciado bajo la Licencia **MPL**. Consulta el archivo [LICENSE](LICENSE.txt) para más detalles.

## 🔗 Enlaces Útiles

- [Documentación Oficial](https://docs.fiscalapi.com)
- [Como obtener mis credenciales](https://docs.fiscalapi.com/credentials-info)
- [Portal de FiscalAPI](https://fiscalapi.com)
- [Soporte técnico](https://fiscalapi.com/contact-us)
- [Certificados de prueba](https://docs.fiscalapi.com/tax-files-info)
- [Postman Collection](https://documenter.getpostman.com/view/4346593/2sB2j4eqXr)
- [SDKs en otros lenguajes](https://docs.fiscalapi.com/sdks)
---

Desarrollado con ❤️ por [Fiscalapi](https://www.fiscalapi.com)
