from decimal import Decimal
from enum import Enum, IntEnum
from pydantic import BaseModel, ConfigDict, Field
from fiscalapi.models.common_models import BaseDto, CatalogDto, PagedListFilters
from fiscalapi.models.carta_porte_models import CartaPorteComplement
from fiscalapi.models.comercio_exterior_models import ComercioExteriorComplement
from typing import Literal, Optional, Union
from datetime import date, datetime

# products models

class ProductTax(BaseDto):
    """Modelo impuesto de producto."""
    
    rate: Decimal = Field(default=..., ge=0, le=1, alias="rate", description="Tasa de impuesto")
    
    tax_id: Optional[str] = Field(default=None, alias="taxId", description="Impuesto: clave del catálogo c_Impuesto del SAT (\"001\" ISR, \"002\" IVA, \"003\" IEPS). La valida el API.")
    tax: Optional[CatalogDto] = Field(default=None, alias="tax", description="Impuesto expandido")

    tax_flag_id: Optional[str] = Field(default=None, alias="taxFlagId", description="Naturaleza del impuesto: \"T\" (traslado) o \"R\" (retención). La valida el API.")
    tax_flag: Optional[CatalogDto] = Field(default=None, alias="taxFlag", description="Traslado o Retención expandido")
    
    tax_type_id: Optional[str] = Field(default=None, alias="taxTypeId", description="Tipo factor: clave del catálogo c_TipoFactor del SAT (\"Tasa\", \"Cuota\" o \"Exento\"). La valida el API.")
    tax_type: Optional[CatalogDto] = Field(default=None, alias="taxType",  description="Tipo de impuesto expandido")
    tenant_id: Optional[str] = Field(default=None, alias="tenantId", description="ID del tenant al que pertenece el impuesto del producto. Solo lectura.")
    
    
    model_config = ConfigDict(populate_by_name=True)

class Product(BaseDto):
    """Modelo producto."""
    description: str = Field(default=..., alias="description")
    unit_price: Decimal = Field(default=..., alias="unitPrice")
    
    sat_unit_measurement_id: Optional[str] = Field(default="H87", alias="satUnitMeasurementId", description="Unidad de medida SAT")
    sat_unit_measurement: Optional[CatalogDto] = Field(default=None, alias="satUnitMeasurement", description="Unidad de medida SAT expandida")
    
    sat_tax_object_id: Optional[str] = Field(default="02", alias="satTaxObjectId", description="Objeto de impuesto SAT")
    sat_tax_object: Optional[CatalogDto] = Field(default=None, alias="satTaxObject", description="Objeto de impuesto SAT expandido")
    
    sat_product_code_id: Optional[str] = Field(default="01010101", alias="satProductCodeId", description="Código de producto SAT")
    sat_product_code: Optional[CatalogDto] = Field(default=None, alias="satProductCode", description="Código de producto SAT expandido")
    
    product_taxes: Optional[list[ProductTax]] = Field(default=None, alias="productTaxes", description="Impuestos del producto")
    tenant_id: Optional[str] = Field(default=None, alias="tenantId", description="ID del tenant al que pertenece el producto. Solo lectura.")
    
    
    
    model_config = ConfigDict(populate_by_name=True)


class ProductListFilters(PagedListFilters):
    """Filtros de ``products.get_list`` (GET /api/v4/products). Sin ninguno, la lista es la de siempre (primera página;
    sin ``page_size``, el API usa 10)."""

    search: Optional[str] = Field(default=None, alias="search", description="Texto a buscar, de 2 a 100 caracteres y sin distinguir mayúsculas: los productos cuya descripción o clave de producto o servicio del SAT lo contiene.")


# people models

class CreditBalance(BaseModel):
    """Saldo de una persona para un tipo de crédito (Person.balances).

    Un tipo ausente tiene saldo 0; un tipo que este SDK no conoce conserva su número en credit_type.
    """

    credit_type: int = Field(default=..., alias="creditType", description="Tipo de crédito: 1 timbres, 2 créditos de validación, 3 créditos de ticket.")
    available: int = Field(default=..., alias="available", description="Saldo disponible.")

    model_config = ConfigDict(populate_by_name=True)


class Person(BaseDto):
    """Modelo persona en FiscalAPI."""

    legal_name: Optional[str] = Field(default=None, alias="legalName", description="Razón social de la persona sin régimen de capital.")
    email: Optional[str] = Field(default=None, alias="email", description="Correo electrónico de la persona. El API valida el formato.")
    password: Optional[str] = Field(default=None, alias="password", description="Contraseña para acceder al dashboard. Opcional al crear (sin ella la persona no inicia sesión con contraseña) y obligatoria solo si login_enabled es True; al actualizar, None o vacía conserva la actual. En None no se envía. El API nunca la devuelve.")
    login_enabled: Optional[bool] = Field(default=None, alias="loginEnabled", description="Acceso al portal (inicio de sesión en el dashboard); no afecta a la API key. Al crear, None o False: la persona nace sin acceso. Al actualizar, None no se envía y no cambia el acceso actual; True lo da (la persona debe tener contraseña o recibirla en password) y False lo quita. Solo lo cambia el owner del tenant, y el owner siempre lo tiene. En las respuestas llega el acceso efectivo.")
    phone_number: Optional[str] = Field(default=None, alias="phoneNumber", description="Teléfono de la persona.")
    sat_tax_regime_id: Optional[str] = Field(default=None, alias="satTaxRegimeId", description="Código del régimen fiscal: clave del catálogo c_RegimenFiscal del SAT. La valida el API.")
    sat_tax_regime: Optional[CatalogDto] = Field(default=None, alias="satTaxRegime", description="Código del régimen fiscal expandido.")
    sat_cfdi_use_id: Optional[str] = Field(default=None, alias="satCfdiUseId", description="Código de uso del CFDI: clave del catálogo c_UsoCFDI del SAT. La valida el API.")
    sat_cfdi_use: Optional[CatalogDto] = Field(default=None, alias="satCfdiUse", description="Código de uso del CFDI expandido.")
    user_type_id: Optional[str] = Field(default=None, alias="userTypeId", description="Tipo de persona: C (cliente, por omisión al crear) o U (usuario). T (tenant) solo llega en respuestas: el API lo rechaza al crear y al actualizar solo lo acepta si la persona ya es T.")
    user_type: Optional[CatalogDto] = Field(default=None, alias="userType", description="Tipo de persona expandido.")
    tin: Optional[str] = Field(default=None, alias="tin", description="RFC del emisor (Tax Identification Number).")
    zip_code: Optional[str] = Field(default=None, alias="zipCode", description="Código postal del emisor.")
    curp: Optional[str] = Field(default=None, alias="curp", description="CURP de la persona.")
    base64_photo: Optional[str] = Field(default=None, alias="base64Photo", description="Foto de perfil en formato base64.")
    tax_password: Optional[str] = Field(default=None, alias="taxPassword", description="Contraseña de la llave privada (.key) que la persona guarda en su perfil. El API no la usa para sellar (al timbrar usa la de los certificados registrados o la de tax_credentials). Con valor solo para la propia persona y el owner del tenant; los demás reciben None. Al actualizar, None la conserva y \"\" la borra.")
    available_balance: Optional[Decimal] = Field(default=None, alias="availableBalance", description="Saldo disponible en la cuenta.")
    committed_balance: Optional[Decimal] = Field(default=None, alias="committedBalance", description="Campo heredado: el API ya no lo calcula y siempre vale 0 (solo lectura). Para el saldo use available_balance o balances.")
    available_validation_balance: Optional[int] = Field(default=None, alias="availableValidationBalance", description="Créditos de validación SAT disponibles en la cuenta.")
    balances: Optional[list[CreditBalance]] = Field(default=None, alias="balances", description="Saldos por tipo de crédito (solo lectura). Solo aparecen los tipos que la persona ha tenido.")
    manifest_status_id: Optional[str] = Field(default=None, alias="manifestStatusId", description="Estado de la carta manifiesto de la persona.")
    manifest_status: Optional[CatalogDto] = Field(default=None, alias="manifestStatus", description="Estado de la carta manifiesto expandido.")
    tenant_id: Optional[str] = Field(default=None, alias="tenantId", description="ID del tenant al que pertenece el emisor.")
    tenant: Optional[CatalogDto] = Field(default=None, alias="tenant", description="Tenant expandido.")
    is_owner: Optional[bool] = Field(default=None, alias="isOwner", description="True si la persona es el owner de su tenant (solo lectura).")
    valid_to: Optional[datetime] = Field(default=None, alias="validTo", description="Fin de vigencia de la persona (solo lectura). La asigna el API; casi siempre es None y es informativa (no limita el timbrado ni el acceso al API).")
    country_id: Optional[str] = Field(default=None, alias="countryId", description="Código del país de residencia para extranjeros (catálogo c_Pais).")
    foreign_tin: Optional[str] = Field(default=None, alias="foreignTin", description="Número de identificación fiscal del extranjero.")
    country: Optional[CatalogDto] = Field(default=None, alias="country", description="País de residencia fiscal expandido (solo lectura).")
    billing_scheme_id: Optional[str] = Field(default=None, alias="billingSchemeId", description="Clave del esquema de cobro de la persona, por ejemplo \"Prepaid\" o \"PayAsYouGo\" (solo lectura).")
    billing_scheme: Optional[CatalogDto] = Field(default=None, alias="billingScheme", description="Esquema de cobro expandido (solo lectura).")
    payment_term_id: Optional[str] = Field(default=None, alias="paymentTermId", description="Clave del plazo de pago de la persona, por ejemplo \"30\"; puede venir None (solo lectura).")
    payment_term: Optional[CatalogDto] = Field(default=None, alias="paymentTerm", description="Plazo de pago expandido, por ejemplo \"30 días\"; puede venir None (solo lectura).")

    model_config = ConfigDict(populate_by_name=True)


class PersonListFilters(PagedListFilters):
    """Filtros de ``people.get_list`` (GET /api/v4/people). Sin ninguno, la lista es la de siempre (primera página;
    sin ``page_size``, el API usa 50)."""

    search: Optional[str] = Field(default=None, alias="search", description="Texto a buscar, de 2 a 100 caracteres y sin distinguir mayúsculas: las personas cuya razón social, RFC o correo lo contiene.")
    user_type_id: Optional[str] = Field(default=None, alias="userTypeId", description="Tipo de persona (Person.user_type_id): T (tenant), U (usuario) o C (cliente), en mayúsculas.")


class EmployeeData(BaseDto):
    """Modelo empleado para CFDI de nomina."""

    employer_person_id: Optional[str] = Field(default=None, alias="employerPersonId")
    employee_person_id: Optional[str] = Field(default=None, alias="employeePersonId")
    social_security_number: Optional[str] = Field(default=None, alias="socialSecurityNumber")
    labor_relation_start_date: Optional[datetime] = Field(default=None, alias="laborRelationStartDate")
    seniority: Optional[str] = Field(default=None, alias="seniority")
    sat_contract_type_id: Optional[str] = Field(default=None, alias="satContractTypeId")
    sat_contract_type: Optional[CatalogDto] = Field(default=None, alias="satContractType")
    sat_unionized_status_id: Optional[str] = Field(default=None, alias="satUnionizedStatusId")
    sat_unionized_status: Optional[CatalogDto] = Field(default=None, alias="satUnionizedStatus")
    sat_tax_regime_type_id: Optional[str] = Field(default=None, alias="satTaxRegimeTypeId")
    sat_tax_regime_type: Optional[CatalogDto] = Field(default=None, alias="satTaxRegimeType")
    sat_workday_type_id: Optional[str] = Field(default=None, alias="satWorkdayTypeId")
    sat_workday_type: Optional[CatalogDto] = Field(default=None, alias="satWorkdayType")
    sat_job_risk_id: Optional[str] = Field(default=None, alias="satJobRiskId")
    sat_job_risk: Optional[CatalogDto] = Field(default=None, alias="satJobRisk")
    sat_payment_periodicity_id: Optional[str] = Field(default=None, alias="satPaymentPeriodicityId")
    sat_payment_periodicity: Optional[CatalogDto] = Field(default=None, alias="satPaymentPeriodicity")
    employee_number: Optional[str] = Field(default=None, alias="employeeNumber")
    sat_bank_id: Optional[str] = Field(default=None, alias="satBankId")
    sat_bank: Optional[CatalogDto] = Field(default=None, alias="satBank")
    sat_payroll_state_id: Optional[str] = Field(default=None, alias="satPayrollStateId")
    sat_payroll_state: Optional[CatalogDto] = Field(default=None, alias="satPayrollState")
    department: Optional[str] = Field(default=None, alias="department")
    position: Optional[str] = Field(default=None, alias="position")
    bank_account: Optional[str] = Field(default=None, alias="bankAccount")
    base_salary_for_contributions: Optional[Decimal] = Field(default=None, alias="baseSalaryForContributions")
    integrated_daily_salary: Optional[Decimal] = Field(default=None, alias="integratedDailySalary")
    subcontractor_rfc: Optional[str] = Field(default=None, alias="subcontractorRfc")
    time_percentage: Optional[Decimal] = Field(default=None, alias="timePercentage")

    model_config = ConfigDict(populate_by_name=True)


class EmployerData(BaseDto):
    """Modelo empleador para CFDI de nomina."""

    person_id: Optional[str] = Field(default=None, alias="personId")
    employer_registration: Optional[str] = Field(default=None, alias="employerRegistration")
    origin_employer_tin: Optional[str] = Field(default=None, alias="originEmployerTin")
    sat_fund_source_id: Optional[str] = Field(default=None, alias="satFundSourceId")
    sat_fund_source: Optional[CatalogDto] = Field(default=None, alias="satFundSource")
    own_resource_amount: Optional[Decimal] = Field(default=None, alias="ownResourceAmount")

    model_config = ConfigDict(populate_by_name=True)


class TaxFile(BaseDto):
        """Modelo TaxFile que representa un componente de un par CSD: certificado (.cer) o llave privada (.key)."""

        person_id: Optional[str] = Field(default=None, alias="personId", description="Id de la persona propietaria del certificado.")
        tin: Optional[str] = Field(default=None, alias="tin", description="RFC de la persona. Opcional al subir: si se omite, el API usa el RFC de la persona; si se envía, debe ser el RFC de la persona (sin distinguir mayúsculas) o el API responde 400 con la falla en Tin. El API siempre devuelve el RFC de la persona.")
        base64_file: Optional[str] = Field(default=None, alias="base64File", description="Archivo certificado o llave privada en formato base64.")
        file_type: Optional[int] = Field(default=None, alias="fileType", description="Tipo de archivo: 0 certificado CSD (.cer), 1 llave privada CSD (.key), 2 certificado FIEL (.cer), 3 llave privada FIEL (.key). El API valida el valor.")
        password: Optional[str] = Field(default=None, alias="password", description="Contraseña de la llave privada. Solo se envía al subir (tax_files.create()): en las consultas (get_list(), get_by_id() y la respuesta de create()) el API la devuelve vacía (''); solo get_default_values() la devuelve.")
        valid_from: Optional[datetime] = Field(default=None, alias="validFrom", description="Fecha de inicio de vigencia del certificado o llave privada.")
        valid_to: Optional[datetime] = Field(default=None, alias="validTo", description="Fecha de fin de vigencia del certificado o llave privada.")
        sequence: Optional[int] = Field(default=None, alias="sequence", description="Numero de secuencia que identifica el par entre certificado y llave privada.")

        model_config = ConfigDict(
            populate_by_name=True
        )
        

# invoices models


# ===== Issuer/Recipient sub-models for Invoice =====

class InvoiceIssuerEmployerData(BaseDto):
    """Datos del empleador para el emisor en CFDI de nómina."""
    curp: Optional[str] = Field(default=None, alias="curp")
    employer_registration: Optional[str] = Field(default=None, alias="employerRegistration")
    origin_employer_tin: Optional[str] = Field(default=None, alias="originEmployerTin")
    sat_fund_source_id: Optional[str] = Field(default=None, alias="satFundSourceId")
    own_resource_amount: Optional[Decimal] = Field(default=None, alias="ownResourceAmount")

    model_config = ConfigDict(populate_by_name=True)


class InvoiceRecipientEmployeeData(BaseDto):
    """Datos del empleado para el receptor en CFDI de nómina."""
    curp: Optional[str] = Field(default=None, alias="curp")
    social_security_number: Optional[str] = Field(default=None, alias="socialSecurityNumber")
    labor_relation_start_date: Optional[datetime] = Field(default=None, alias="laborRelationStartDate")
    seniority: Optional[str] = Field(default=None, alias="seniority")
    sat_contract_type_id: Optional[str] = Field(default=None, alias="satContractTypeId")
    sat_unionized_status_id: Optional[str] = Field(default=None, alias="satUnionizedStatusId")
    sat_workday_type_id: Optional[str] = Field(default=None, alias="satWorkdayTypeId")
    sat_tax_regime_type_id: Optional[str] = Field(default=None, alias="satTaxRegimeTypeId")
    employee_number: Optional[str] = Field(default=None, alias="employeeNumber")
    department: Optional[str] = Field(default=None, alias="department")
    position: Optional[str] = Field(default=None, alias="position")
    sat_job_risk_id: Optional[str] = Field(default=None, alias="satJobRiskId")
    sat_payment_periodicity_id: Optional[str] = Field(default=None, alias="satPaymentPeriodicityId")
    sat_bank_id: Optional[str] = Field(default=None, alias="satBankId")
    bank_account: Optional[str] = Field(default=None, alias="bankAccount")
    base_salary_for_contributions: Optional[Decimal] = Field(default=None, alias="baseSalaryForContributions")
    integrated_daily_salary: Optional[Decimal] = Field(default=None, alias="integratedDailySalary")
    sat_payroll_state_id: Optional[str] = Field(default=None, alias="satPayrollStateId")

    model_config = ConfigDict(populate_by_name=True)


class TaxCredential(BaseModel):
    """Modelo para los sellos del emisor (archivos .cer y .key)."""
    base64_file: str = Field(default=..., alias="base64File", description="Archivo en formato base64.")
    file_type: int = Field(default=..., alias="fileType", description="Tipo de archivo: 0 para certificado, 1 para llave privada (el par CSD). El API valida el valor.")
    password: Optional[str] = Field(default=None, alias="password", description="Contraseña de la llave privada. Requerida en el objeto .key (file_type 1); en el .cer el API no la usa.")

    model_config = ConfigDict(populate_by_name=True)


class InvoiceIssuer(BaseDto):
    """Modelo para el emisor de la factura."""
    id: Optional[str] = Field(default=None, alias="id", description="ID de la persona (emisora) en fiscalapi.")
    tin: Optional[str] = Field(default=None, alias="tin", description="RFC del emisor (Tax Identification Number).")
    legal_name: Optional[str] = Field(default=None, alias="legalName", description="Razón social del emisor sin regimen de capital.")
    tax_regime_code: Optional[str] = Field(default=None, alias="taxRegimeCode", description="Código del régimen fiscal del emisor.")
    employer_data: Optional[InvoiceIssuerEmployerData] = Field(default=None, alias="employerData", description="Datos del empleador para CFDI de nómina.")
    tax_credentials: Optional[list[TaxCredential]] = Field(default=None, alias="taxCredentials", description="Sellos del emisor (archivos .cer y .key).")

    model_config = ConfigDict(populate_by_name=True)


class InvoiceRecipient(BaseDto):
    """Modelo para el receptor de la factura."""
    id: Optional[str] = Field(default=None, alias="id", description="ID de la persona (receptora) en fiscalapi.")
    tin: Optional[str] = Field(default=None, alias="tin", description="RFC del receptor (Tax Identification Number).")
    legal_name: Optional[str] = Field(default=None, alias="legalName", description="Razón social del receptor sin regimen de capital.")
    zip_code: Optional[str] = Field(default=None, alias="zipCode", description="Código postal del receptor.")
    tax_regime_code: Optional[str] = Field(default=None, alias="taxRegimeCode", description="Código del régimen fiscal del receptor.")
    cfdi_use_code: Optional[str] = Field(default=None, alias="cfdiUseCode", description="Código del uso CFDI.")
    email: Optional[str] = Field(default=None, description="Correo electrónico del receptor.")
    foreign_country_code: Optional[str] = Field(default=None, alias="foreignCountryCode", description="[Deprecado] El API no expone este campo; usa country_id en su lugar.")
    country_id: Optional[str] = Field(default=None, alias="countryId", description="Código del país de residencia para extranjeros (catálogo c_Pais).")
    foreign_tin: Optional[str] = Field(default=None, alias="foreignTin", description="Número de identificación fiscal del extranjero.")
    employee_data: Optional[InvoiceRecipientEmployeeData] = Field(default=None, alias="employeeData", description="Datos del empleado para CFDI de nómina.")

    model_config = ConfigDict(populate_by_name=True)


# ===== InvoiceItem sub-models =====

class ItemTax(BaseDto):
    """Modelo para los impuestos aplicables a un producto o servicio."""
    tax_code: Optional[str] = Field(default=None, alias="taxCode", description="Código del impuesto.")
    tax_type_code: Optional[str] = Field(default=None, alias="taxTypeCode", description="Tipo de factor.")
    tax_rate: Optional[Decimal] = Field(default=None, alias="taxRate", description="Tasa del impuesto.")
    base: Optional[Decimal] = Field(default=None, alias="base", description="Base en las unidades de la cuota, hasta 6 decimales. Obligatoria con Cuota; con Tasa o Exento FiscalAPI la calcula. En la respuesta de get_by_id con details=True y de create, la base con la que se timbró el traslado o la retención, en la moneda de la factura.")
    tax_flag_code: Optional[str] = Field(default=None, alias="taxFlagCode", description="Código que indica la naturaleza del impuesto. (T)raslado o (R)etención.")
    amount: Optional[Decimal] = Field(default=None, alias="amount", description="Importe del traslado o la retención tal como se timbró, en la moneda de la factura. Llega en get_by_id con details=True y en la respuesta de create; al crear no se envía. Solo lectura.")

    model_config = ConfigDict(populate_by_name=True)


class ItemOnBehalfOf(BaseDto):
    """Modelo para la información de cuenta de terceros en un concepto."""
    tin: Optional[str] = Field(default=None, alias="tin", description="RFC del tercero.")
    legal_name: Optional[str] = Field(default=None, alias="legalName", description="Razón social del tercero.")
    tax_regime_code: Optional[str] = Field(default=None, alias="taxRegimeCode", description="Régimen fiscal del tercero.")
    zip_code: Optional[str] = Field(default=None, alias="zipCode", description="Código postal del tercero.")

    model_config = ConfigDict(populate_by_name=True)


class ItemCustomsInfo(BaseDto):
    """Modelo para la información aduanera de un concepto."""
    customs_number: Optional[str] = Field(default=None, alias="customsNumber", description="Número de pedimento aduanero.")

    model_config = ConfigDict(populate_by_name=True)


class ItemPropertyInfo(BaseDto):
    """Modelo para la información predial de un concepto."""
    number: Optional[str] = Field(default=None, alias="number", description="Número de cuenta predial.")

    model_config = ConfigDict(populate_by_name=True)


class ItemPart(BaseDto):
    """Modelo para las partes de un concepto."""
    item_code: Optional[str] = Field(default=None, alias="itemCode", description="Código SAT del producto o servicio.")
    item_sku: Optional[str] = Field(default=None, alias="itemSku", description="SKU o clave del sistema externo.")
    quantity: Optional[Decimal] = Field(default=None, alias="quantity", description="Cantidad.")
    unit_of_measurement_code: Optional[str] = Field(default=None, alias="unitOfMeasurementCode", description="Código SAT de la unidad de medida.")
    description: Optional[str] = Field(default=None, alias="description", description="Descripción de la parte.")
    unit_price: Optional[Decimal] = Field(default=None, alias="unitPrice", description="Precio unitario.")
    customs_info: Optional[list["ItemCustomsInfo"]] = Field(default=None, alias="customsInfo", description="Información aduanera.")

    model_config = ConfigDict(populate_by_name=True)


class InvoiceItem(BaseDto):
    """Modelo para los conceptos de la factura (productos o servicios)."""
    id: Optional[str] = Field(default=None, alias="id", description="ID del producto en fiscalapi.")
    item_code: Optional[str] = Field(default=None, alias="itemCode", description="Código SAT del producto o servicio.")
    item_sku: Optional[str] = Field(default=None, alias="itemSku", description="SKU o clave del sistema externo.")
    quantity: Optional[Decimal] = Field(default=None, alias="quantity", description="Cantidad del producto o servicio.")
    unit_of_measurement_code: Optional[str] = Field(default=None, alias="unitOfMeasurementCode", description="Código SAT de la unidad de medida.")
    description: Optional[str] = Field(default=None, alias="description", description="Descripción del producto o servicio.")
    unit_price: Optional[Decimal] = Field(default=None, alias="unitPrice", description="Precio unitario del producto o servicio.")
    discount: Optional[Decimal] = Field(default=None, alias="discount", description="Cantidad monetaria del descuento aplicado.")
    amount: Optional[Decimal] = Field(default=None, alias="amount", description="Importe del concepto tal como se timbró, en la moneda de la factura. Llega en get_by_id con details=True y en la respuesta de create; al crear no se envía. Solo lectura.")
    tax_object_code: Optional[str] = Field(default=None, alias="taxObjectCode", description="Código SAT de obligaciones de impuesto.")
    item_taxes: Optional[list[ItemTax]] = Field(default=None, alias="itemTaxes", description="Impuestos aplicables al producto o servicio.")
    on_behalf_of: Optional[ItemOnBehalfOf] = Field(default=None, alias="onBehalfOf", description="Información de cuenta de terceros.")
    customs_info: Optional[list[ItemCustomsInfo]] = Field(default=None, alias="customsInfo", description="Información aduanera.")
    property_info: Optional[list[ItemPropertyInfo]] = Field(default=None, alias="propertyInfo", description="Información predial.")
    parts: Optional[list[ItemPart]] = Field(default=None, alias="parts", description="Partes del concepto.")
    ticket_id: Optional[str] = Field(default=None, alias="ticketId", description="Id del ticket de Auto CFDI que este concepto factura. Solo en una factura global de ingreso (tipo I con global_information) con el emisor por referencia (issuer.id); un ticket puede ir en varios conceptos, uno por grupo de objeto de impuesto e impuestos. En None no se envía.")

    model_config = ConfigDict(populate_by_name=True)

class GlobalInformation(BaseDto):
    """Modelo para la información global de la factura global."""
    periodicity_code: str = Field(default=..., alias="periodicityCode", description="Código SAT de la periodicidad de la factura global.")
    month_code: str = Field(default=..., alias="monthCode", description="Código SAT del mes de la factura global.")
    year: int = Field(default=..., description="Año de la factura global a 4 dígitos.")

    model_config = ConfigDict(populate_by_name=True)


class RelatedInvoice(BaseDto):
    """Modelo para representar la relacion entre la factura actual y otras facturas previas."""
    relationship_type_code: str = Field(default=..., alias="relationshipTypeCode", description="Código de la relación de la factura relacionada.")
    uuid: str = Field(default=..., description="UUID de la factura relacionada.")

    model_config = ConfigDict(populate_by_name=True)


class PaidInvoiceTax(BaseDto):
    """Modelo para los impuestos aplicables a la factura pagada."""
    tax_code: str = Field(default=..., alias="taxCode", description="Código del impuesto.")
    tax_type_code: str = Field(default=..., alias="taxTypeCode", description="Tipo de factor.")
    tax_rate: Decimal = Field(default=..., alias="taxRate", description="Tasa del impuesto.")
    tax_flag_code: Optional[str] = Field(default=None, alias="taxFlagCode", description="Código que indica la naturaleza del impuesto. (T)raslado o (R)etención.")
    
    model_config = ConfigDict(populate_by_name=True)
    
class PaidInvoice(BaseDto):
    """Modelo para las facturas pagadas con el pago recibido."""
    uuid: str = Field(default=..., alias="uuid", description="UUID de la factura pagada.")
    series: Optional[str] = Field(default=None, alias="series", description="Serie de la factura pagada.")
       
    partiality_number: int = Field(default=..., alias="partialityNumber", description="Número de parcialidad.")
    sub_total: Optional[Decimal] = Field(default=None, alias="subTotal", description="Subtotal de la factura pagada.")
    previous_balance: Decimal = Field(default=..., alias="previousBalance", description="Saldo anterior de la factura pagada.")
    payment_amount: Decimal = Field(default=..., alias="paymentAmount", description="Monto pagado de la factura.")
    remaining_balance: Decimal = Field(default=..., alias="remainingBalance", description="Saldo restante de la factura pagada.")
    
    number: Optional[str] = Field(default=None, alias="number", description="Folio de la factura pagada.")
    currency_code: str = Field(default="MXN", alias="currencyCode", description="Código de la moneda utilizada en la factura pagada.")
    tax_object_code: str = Field(default=..., alias="taxObjectCode", description="Código de obligaciones de impuesto.")
    equivalence: Optional[Decimal] = Field(default=Decimal("1"), description="Equivalencia de la moneda. Este campo es obligatorio cuando la moneda del documento relacionado (PaidInvoice.CurrencyCode) difiere de la moneda en que se realiza el pago ( InvoicePayment.CurrencyCode).")
    paid_invoice_taxes: list[PaidInvoiceTax] = Field(default=..., alias="paidInvoiceTaxes", description="Impuestos aplicables a la factura pagada.")
    
    model_config = ConfigDict(populate_by_name=True)
    

    
class InvoicePayment(BaseDto):
    """Modelo para los pagos recibidos para liquidar la factura."""
    payment_date: str = Field(default=..., alias="paymentDate", description="Fecha de pago.")
    payment_form_code: str = Field(default=..., alias="paymentFormCode", description="Código de la forma de pago.")
    
    currency_code: str = Field(default="MXN", alias="currencyCode", description="Código de la moneda utilizada en el pago: una clave del catálogo c_Moneda del SAT, en mayúsculas, distinta de XXX.")
    exchange_rate: Optional[Decimal] = Field(default=None, alias="exchangeRate", description="Tipo de cambio de la moneda del pago a MXN. Obligatorio con una moneda distinta de MXN; con MXN puede omitirse.")
    amount: Decimal = Field(default=..., description="Monto del pago.")
    source_bank_tin: Optional[str] = Field(default=None, alias="sourceBankTin", description="RFC del banco origen. (Rfc del banco emisor del pago)")
    source_bank_account: Optional[str] = Field(default=None, alias="sourceBankAccount", description="Cuenta bancaria origen. (Cuenta bancaria del banco emisor del pago)")
    target_bank_tin: Optional[str] = Field(default=None, alias="targetBankTin", description="RFC del banco destino. (Rfc del banco receptor del pago)")
    target_bank_account: Optional[str] = Field(default=None, alias="targetBankAccount", description="Cuenta bancaria destino (Cuenta bancaria del banco receptor del pago)")
    paid_invoices: list[PaidInvoice] = Field(default=..., alias="paidInvoices", description="Facturas pagadas con el pago recibido.")
    
    model_config = ConfigDict(populate_by_name=True)



# ===== Complement models =====

class LocalTax(BaseDto):
    """Modelo para impuestos locales."""
    tax_name: Optional[str] = Field(default=None, alias="taxName", description="Nombre del impuesto local.")
    tax_rate: Optional[Decimal] = Field(default=None, alias="taxRate", description="Tasa del impuesto local.")
    tax_amount: Optional[Decimal] = Field(default=None, alias="taxAmount", description="Monto del impuesto local.")
    tax_flag_code: Optional[str] = Field(default=None, alias="taxFlagCode", description="Traslado o Retención.")

    model_config = ConfigDict(populate_by_name=True)


class LocalTaxesComplement(BaseDto):
    """Modelo para el complemento de impuestos locales."""
    taxes: Optional[list[LocalTax]] = Field(default=None, alias="taxes", description="Lista de impuestos locales.")

    model_config = ConfigDict(populate_by_name=True)


class PaymentComplement(BaseDto):
    """Modelo para el complemento de pago."""
    payment_date: Optional[str] = Field(default=None, alias="paymentDate", description="Fecha de pago.")
    payment_form_code: Optional[str] = Field(default=None, alias="paymentFormCode", description="Código de la forma de pago.")
    currency_code: Optional[str] = Field(default=None, alias="currencyCode", description="Código de la moneda.")
    exchange_rate: Optional[Decimal] = Field(default=None, alias="exchangeRate", description="Tipo de cambio de la moneda del pago a MXN. Obligatorio con una moneda distinta de MXN; con MXN puede omitirse.")
    amount: Optional[Decimal] = Field(default=None, alias="amount", description="Monto del pago.")
    operation_number: Optional[str] = Field(default=None, alias="operationNumber", description="Número de operación.")
    source_bank_tin: Optional[str] = Field(default=None, alias="sourceBankTin", description="RFC del banco origen.")
    source_bank_account: Optional[str] = Field(default=None, alias="sourceBankAccount", description="Cuenta bancaria origen.")
    target_bank_tin: Optional[str] = Field(default=None, alias="targetBankTin", description="RFC del banco destino.")
    target_bank_account: Optional[str] = Field(default=None, alias="targetBankAccount", description="Cuenta bancaria destino.")
    foreign_bank_name: Optional[str] = Field(default=None, alias="foreignBankName", description="Nombre del banco ordenante extranjero. Obligatorio cuando source_bank_tin es XEXX010101000.")
    payment_type_code: Optional[str] = Field(default=None, alias="paymentTypeCode", description="Tipo de cadena de pago (TipoCadPago): 01, SPEI. Los cuatro datos del comprobante van juntos o no van.")
    base64_payment_certificate: Optional[str] = Field(default=None, alias="base64PaymentCertificate", description="Certificado del comprobante de pago, en base64 (CertPago).")
    payment_original_string: Optional[str] = Field(default=None, alias="paymentOriginalString", description="Cadena original del comprobante de pago (CadPago).")
    signature_value: Optional[str] = Field(default=None, alias="signatureValue", description="Sello digital del comprobante de pago, en base64 (SelloPago).")
    paid_invoices: Optional[list["PaidInvoice"]] = Field(default=None, alias="paidInvoices", description="Facturas pagadas.")

    model_config = ConfigDict(populate_by_name=True)


# ----- Payroll sub-models -----

class PayrollStockOptions(BaseDto):
    """Opciones de acciones para percepciones de nómina."""
    market_price: Optional[Decimal] = Field(default=None, alias="marketPrice", description="Valor de mercado.")
    grant_price: Optional[Decimal] = Field(default=None, alias="grantPrice", description="Precio de ejercicio.")

    model_config = ConfigDict(populate_by_name=True)


class PayrollOvertime(BaseDto):
    """Horas extra para percepciones de nómina."""
    days: Optional[int] = Field(default=None, alias="days", description="Días de horas extra.")
    hours_type_code: Optional[str] = Field(default=None, alias="hoursTypeCode", description="Tipo de horas.")
    extra_hours: Optional[int] = Field(default=None, alias="extraHours", description="Cantidad de horas extra.")
    amount_paid: Optional[Decimal] = Field(default=None, alias="amountPaid", description="Monto pagado.")

    model_config = ConfigDict(populate_by_name=True)


class PayrollEarning(BaseDto):
    """Percepción de nómina."""
    earning_type_code: Optional[str] = Field(default=None, alias="earningTypeCode", description="Tipo de percepción.")
    code: Optional[str] = Field(default=None, alias="code", description="Código de la percepción.")
    concept: Optional[str] = Field(default=None, alias="concept", description="Concepto de la percepción.")
    taxed_amount: Optional[Decimal] = Field(default=None, alias="taxedAmount", description="Monto gravado.")
    exempt_amount: Optional[Decimal] = Field(default=None, alias="exemptAmount", description="Monto exento.")
    stock_options: Optional[PayrollStockOptions] = Field(default=None, alias="stockOptions", description="Opciones de acciones.")
    overtime: Optional[list[PayrollOvertime]] = Field(default=None, alias="overtime", description="Horas extra.")

    model_config = ConfigDict(populate_by_name=True)


class PayrollBalanceCompensation(BaseDto):
    """Compensación de saldos a favor."""
    favorable_balance: Optional[Decimal] = Field(default=None, alias="favorableBalance", description="Saldo a favor.")
    year: Optional[int] = Field(default=None, alias="year", description="Año del saldo.")
    remaining_favorable_balance: Optional[Decimal] = Field(default=None, alias="remainingFavorableBalance", description="Remanente del saldo.")

    model_config = ConfigDict(populate_by_name=True)


class PayrollOtherPayment(BaseDto):
    """Otros pagos de nómina."""
    other_payment_type_code: Optional[str] = Field(default=None, alias="otherPaymentTypeCode", description="Tipo de otro pago.")
    code: Optional[str] = Field(default=None, alias="code", description="Código del pago.")
    concept: Optional[str] = Field(default=None, alias="concept", description="Concepto del pago.")
    amount: Optional[Decimal] = Field(default=None, alias="amount", description="Monto del pago.")
    subsidy_caused: Optional[Decimal] = Field(default=None, alias="subsidyCaused", description="Subsidio causado.")
    balance_compensation: Optional[PayrollBalanceCompensation] = Field(default=None, alias="balanceCompensation", description="Compensación de saldos.")

    model_config = ConfigDict(populate_by_name=True)


class PayrollRetirement(BaseDto):
    """Jubilación, pensión o retiro."""
    total_one_time: Optional[Decimal] = Field(default=None, alias="totalOneTime", description="Total por pago único.")
    total_installments: Optional[Decimal] = Field(default=None, alias="totalInstallments", description="Total parcialidades.")
    daily_amount: Optional[Decimal] = Field(default=None, alias="dailyAmount", description="Monto diario.")
    accumulable_income: Optional[Decimal] = Field(default=None, alias="accumulableIncome", description="Ingreso acumulable.")
    non_accumulable_income: Optional[Decimal] = Field(default=None, alias="nonAccumulableIncome", description="Ingreso no acumulable.")

    model_config = ConfigDict(populate_by_name=True)


class PayrollSeverance(BaseDto):
    """Separación o indemnización."""
    total_paid: Optional[Decimal] = Field(default=None, alias="totalPaid", description="Total pagado.")
    years_of_service: Optional[int] = Field(default=None, alias="yearsOfService", description="Años de servicio.")
    last_monthly_salary: Optional[Decimal] = Field(default=None, alias="lastMonthlySalary", description="Último sueldo mensual.")
    accumulable_income: Optional[Decimal] = Field(default=None, alias="accumulableIncome", description="Ingreso acumulable.")
    non_accumulable_income: Optional[Decimal] = Field(default=None, alias="nonAccumulableIncome", description="Ingreso no acumulable.")

    model_config = ConfigDict(populate_by_name=True)


class PayrollEarningsComplement(BaseDto):
    """Contenedor de percepciones de nómina."""
    earnings: Optional[list[PayrollEarning]] = Field(default=None, alias="earnings", description="Percepciones.")
    other_payments: Optional[list[PayrollOtherPayment]] = Field(default=None, alias="otherPayments", description="Otros pagos.")
    retirement: Optional[PayrollRetirement] = Field(default=None, alias="retirement", description="Jubilación.")
    severance: Optional[PayrollSeverance] = Field(default=None, alias="severance", description="Separación.")

    model_config = ConfigDict(populate_by_name=True)


class PayrollDeduction(BaseDto):
    """Deducción de nómina."""
    deduction_type_code: Optional[str] = Field(default=None, alias="deductionTypeCode", description="Tipo de deducción.")
    code: Optional[str] = Field(default=None, alias="code", description="Código de la deducción.")
    concept: Optional[str] = Field(default=None, alias="concept", description="Concepto de la deducción.")
    amount: Optional[Decimal] = Field(default=None, alias="amount", description="Monto de la deducción.")

    model_config = ConfigDict(populate_by_name=True)


class PayrollDisability(BaseDto):
    """Incapacidad de nómina."""
    disability_days: Optional[int] = Field(default=None, alias="disabilityDays", description="Días de incapacidad.")
    disability_type_code: Optional[str] = Field(default=None, alias="disabilityTypeCode", description="Tipo de incapacidad.")
    monetary_amount: Optional[Decimal] = Field(default=None, alias="monetaryAmount", description="Monto monetario.")

    model_config = ConfigDict(populate_by_name=True)


class PayrollComplement(BaseDto):
    """Modelo para el complemento de nómina."""
    version: Optional[str] = Field(default=None, alias="version", description="Versión del complemento de nómina.")
    payroll_type_code: Optional[str] = Field(default=None, alias="payrollTypeCode", description="Tipo de nómina.")
    payment_date: Optional[str] = Field(default=None, alias="paymentDate", description="Fecha de pago.")
    initial_payment_date: Optional[str] = Field(default=None, alias="initialPaymentDate", description="Fecha inicial de pago.")
    final_payment_date: Optional[str] = Field(default=None, alias="finalPaymentDate", description="Fecha final de pago.")
    days_paid: Optional[Decimal] = Field(default=None, alias="daysPaid", description="Días pagados.")
    earnings: Optional[PayrollEarningsComplement] = Field(default=None, alias="earnings", description="Percepciones.")
    deductions: Optional[list[PayrollDeduction]] = Field(default=None, alias="deductions", description="Deducciones.")
    disabilities: Optional[list[PayrollDisability]] = Field(default=None, alias="disabilities", description="Incapacidades.")

    model_config = ConfigDict(populate_by_name=True)



class InvoiceComplement(BaseDto):
    """Modelo contenedor de complementos de factura."""
    local_taxes: Optional[LocalTaxesComplement] = Field(default=None, alias="localTaxes", description="Complemento de impuestos locales.")
    payment: Optional[PaymentComplement] = Field(default=None, alias="payment", description="Complemento de pago.")
    payroll: Optional[PayrollComplement] = Field(default=None, alias="payroll", description="Complemento de nómina.")
    carta_porte: Optional[CartaPorteComplement] = Field(default=None, alias="cartaPorte", description="Complemento carta porte.")
    comercio_exterior: Optional[ComercioExteriorComplement] = Field(default=None, alias="comercioExterior", description="Complemento comercio exterior.")

    model_config = ConfigDict(populate_by_name=True)


class InvoiceResponse(BaseDto):
    """Modelo para la respuesta del SAT después del timbrado de la factura."""
    id: Optional[str] = Field(default=None, description="ID de la respuesta.")
    invoice_id: Optional[str] = Field(default=None, alias="invoiceId", description="ID de la factura a la que pertenece la respuesta.")
    invoice_uuid: Optional[str] = Field(default=None, alias="invoiceUuid", description="Folio Fiscal (UUID) proporcionado por el SAT tras el timbrado de la factura.")
    invoice_certificate_number: Optional[str] = Field(default=None, alias="invoiceCertificateNumber", description="Número de certificado del emisor.")
    invoice_base64_sello: Optional[str] = Field(default=None, alias="invoiceBase64Sello", description="Sello digital del CFDI en formato Base64.")
    invoice_signature_date: Optional[datetime] = Field(default=None, alias="invoiceSignatureDate", description="Fecha y hora de la firma electrónica del CFDI por parte del emisor.")
    invoice_base64_qr_code: Optional[str] = Field(default=None, alias="invoiceBase64QrCode", description="Imagen del código QR en formato Base64.")
    invoice_base64: Optional[str] = Field(default=None, alias="invoiceBase64", description="XML de la factura en formato Base64.")
    sat_base64_sello: Optional[str] = Field(default=None, alias="satBase64Sello", description="Sello digital del SAT en formato Base64.")
    sat_base64_original_string: Optional[str] = Field(default=None, alias="satBase64OriginalString", description="Cadena original de la factura codificada en Base64.")
    sat_certificate_number: Optional[str] = Field(default=None, alias="satCertificateNumber", description="Número de certificado del SAT.")

    model_config = ConfigDict(populate_by_name=True)
    
    
class Invoice(BaseDto):
    """Modelo para la factura."""
    # Request fields (input)
    version_code: Optional[str] = Field(default=None, alias="versionCode", description="Código de la versión de la factura.")
    payment_form_code: Optional[str] = Field(default=None, alias="paymentFormCode", description="Código de la forma de pago.")
    payment_method_code: Optional[str] = Field(default=None, alias="paymentMethodCode", description="Código de método de pago (PUE, PPD).")
    currency_code: Optional[str] = Field(default=None, alias="currencyCode", description="Código de la moneda utilizada.")
    type_code: Optional[str] = Field(default=None, alias="typeCode", description="Código de tipo de factura (I, E, T, N, P).")
    expedition_zip_code: Optional[str] = Field(default=None, alias="expeditionZipCode", description="Código postal del lugar de expedición.")
    pac_confirmation: Optional[str] = Field(default=None, alias="pacConfirmation", description="Confirmación del PAC.")
    series: Optional[str] = Field(default=None, alias="series", description="Serie de la factura.")
    number: Optional[str] = Field(default=None, alias="number", description="Folio de la factura.")
    date: Optional[datetime] = Field(default=None, alias="date", description="Fecha y hora de expedición.")
    payment_conditions: Optional[str] = Field(default=None, alias="paymentConditions", description="Condiciones de pago.")
    exchange_rate: Optional[Decimal] = Field(default=None, alias="exchangeRate", description="Tipo de cambio. Obligatorio con una moneda distinta de MXN y XXX: el del día de la operación. Con MXN y XXX puede omitirse.")
    export_code: Optional[str] = Field(default=None, alias="exportCode", description="Código de exportación.")

    # Main components
    issuer: Optional[InvoiceIssuer] = Field(default=None, alias="issuer", description="El emisor de la factura.")
    recipient: Optional[InvoiceRecipient] = Field(default=None, alias="recipient", description="El receptor de la factura.")
    items: Optional[list[InvoiceItem]] = Field(default=None, alias="items", description="Conceptos de la factura.")
    global_information: Optional[GlobalInformation] = Field(default=None, alias="globalInformation", description="Información global de la factura.")
    related_invoices: Optional[list[RelatedInvoice]] = Field(default=None, alias="relatedInvoices", description="Facturas relacionadas.")
    complement: Optional[InvoiceComplement] = Field(default=None, alias="complement", description="Complementos de la factura.")
    metadata: Optional[dict] = Field(default=None, alias="metadata", description="Metadatos adicionales.")

    # Response fields (output - populated by API)
    consecutive: Optional[int] = Field(default=None, alias="consecutive", description="Consecutivo de facturas por cuenta.")
    subtotal: Optional[Decimal] = Field(default=None, alias="subtotal", description="Subtotal de la factura.")
    discount: Optional[Decimal] = Field(default=None, alias="discount", description="Descuento aplicado.")
    total: Optional[Decimal] = Field(default=None, alias="total", description="Total de la factura.")
    total_transferred_taxes: Optional[Decimal] = Field(default=None, alias="totalTransferredTaxes", description="Total de traslados en la moneda de la factura, con los impuestos locales; 0 en pagos (P) y nómina (N). Llega en get_by_id (con o sin details) y en la respuesta de create. Solo lectura.")
    total_withheld_taxes: Optional[Decimal] = Field(default=None, alias="totalWithheldTaxes", description="Total de retenciones en la moneda de la factura, con los impuestos locales; 0 en pagos (P) y nómina (N). Llega en get_by_id (con o sin details) y en la respuesta de create. Solo lectura.")
    total_federal_transferred_taxes: Optional[Decimal] = Field(default=None, alias="totalFederalTransferredTaxes", description="Parte federal de total_transferred_taxes. Solo con get_by_id con details=True; None sin details y en la respuesta de create. Solo lectura.")
    total_federal_withheld_taxes: Optional[Decimal] = Field(default=None, alias="totalFederalWithheldTaxes", description="Parte federal de total_withheld_taxes. Solo con get_by_id con details=True; None sin details y en la respuesta de create. Solo lectura.")
    total_local_transferred_taxes: Optional[Decimal] = Field(default=None, alias="totalLocalTransferredTaxes", description="Parte local (complemento de impuestos locales) de total_transferred_taxes. Solo con get_by_id con details=True; None sin details y en la respuesta de create. Solo lectura.")
    total_local_withheld_taxes: Optional[Decimal] = Field(default=None, alias="totalLocalWithheldTaxes", description="Parte local (complemento de impuestos locales) de total_withheld_taxes. Solo con get_by_id con details=True; None sin details y en la respuesta de create. Solo lectura.")
    local_taxes: Optional[list[LocalTax]] = Field(default=None, alias="localTaxes", description="Impuestos locales timbrados (tax_rate en porcentaje: 0.20 es 0.20 %; tax_flag_code T o R). Solo con get_by_id con details=True, vacía si la factura no tiene el complemento; None sin details y en la respuesta de create. Solo lectura.")
    uuid: Optional[str] = Field(default=None, alias="uuid", description="UUID de la factura (folio fiscal).")
    status: Optional[CatalogDto] = Field(default=None, alias="status", description="Estatus de la factura.")
    responses: Optional[list[InvoiceResponse]] = Field(default=None, alias="responses", description="Respuestas del SAT.")
    tenant_id: Optional[str] = Field(default=None, alias="tenantId", description="ID del tenant al que pertenece la factura. Solo lectura.")

    # Legacy field for backward compatibility
    payments: Optional[list[InvoicePayment]] = Field(default=None, alias="payments", description="[Deprecado] Use complement.payment en su lugar.")

    model_config = ConfigDict(populate_by_name=True)


class InvoiceListOrder(str, Enum):
    """Valores de ``InvoiceListFilters.order``: el orden de la lista por fecha de creación."""

    ASC = "asc"
    DESC = "desc"


class InvoiceListFilters(PagedListFilters):
    """Filtros de ``invoices.get_list`` (GET /api/v4/invoices). Sin ninguno, la lista es la de siempre (primera página,
    de la más antigua a la más reciente; sin ``page_size``, el API usa 10). ``from_`` lleva el guion bajo porque ``from``
    es palabra reservada de Python."""

    from_: Optional[date] = Field(default=None, alias="from", description="Primer día de la fecha de la factura (incluido), en fecha civil de México. Va junto con to.")
    to: Optional[date] = Field(default=None, alias="to", description="Último día de la fecha de la factura (incluido), en fecha civil de México. Va junto con from_.")
    issuer_tin: Optional[str] = Field(default=None, alias="issuerTin", description="RFC del emisor, exacto.")
    recipient_tin: Optional[str] = Field(default=None, alias="recipientTin", description="RFC del receptor, exacto.")
    type_code: Optional[str] = Field(default=None, alias="typeCode", description="Tipo de comprobante (c_TipoDeComprobante): I, E, T, P o N.")
    status_id: Optional[str] = Field(default=None, alias="statusId", description="Estatus de la factura: B (borrador), V (vigente), C (cancelando) o X (cancelada).")
    series: Optional[str] = Field(default=None, alias="series", description="Serie, exacta.")
    number: Optional[str] = Field(default=None, alias="number", description="Folio, exacto.")
    uuid: Optional[str] = Field(default=None, alias="uuid", description="Folio fiscal (UUID).")
    order: Optional[Literal["asc", "desc"]] = Field(default=None, alias="order", description="Orden por fecha de creación: asc o desc (las más recientes primero); acepta InvoiceListOrder. Sin él, el API usa asc.")


        
class CancelInvoiceRequest(BaseDto):
    """Modelo de cancelación de factura."""
    id: Optional[str] = Field(default=None, alias="id", description="ID de la factura a cancelar. Obligatorio cuando se cancela por referencias.")
    invoice_uuid: Optional[str] = Field(default=None, alias="invoiceUuid", description="UUID de la factura a cancelar. Obligatorio cuando se cancela por valores.")
    tin: Optional[str] = Field(default=None, alias="tin", description="RFC del emisor de la factura. Obligatorio cuando se cancela por valores.")
    cancellation_reason_code: str = Field(default=..., alias="cancellationReasonCode", description="Código del motivo de cancelación, catálogo c_MotivoCancelacion del SAT: 01, 02, 03 o 04. El API valida el valor.")
    replacement_uuid: Optional[str] = Field(default=None, alias="replacementUuid", description="UUID de la factura de reemplazo. Obligatorio si el motivo de cancelación es '01'.")
    tax_credentials: Optional[list[TaxCredential]] = Field(default=None, alias="taxCredentials", description="Sellos del emisor. Obligatorio cuando se cancela por valores.")

    model_config = ConfigDict(populate_by_name=True)

class CancelInvoiceResponse(BaseDto):
    """Modelo de respuesta para la cancelación de factura."""
    base64_cancellation_acknowledgement: Optional[str] = Field(default=None, alias="base64CancellationAcknowledgement", description="Acuse de cancelación en formato base64. Contiene el XML del acuse de cancelación del SAT codificado en base64.")
    invoice_uuids: Optional[dict[str, str]] = Field(default=None, alias="invoiceUuids", description="Diccionario de UUIDs de facturas con su respectivo código de estatus de cancelación. La llave es el UUID de la factura y el valor es el código de estatus.")

    model_config = ConfigDict(populate_by_name=True)


class CreatePdfRequest(BaseDto):
    """Modelo para la generación de PDF de una factura."""
    invoice_id: str = Field(default=..., alias="invoiceId", description="ID de la factura para la cual se generará el PDF.")
    band_color: Optional[str] = Field(default=None, alias="bandColor", description="Color de la banda del PDF en formato hexadecimal. Ejemplo: '#FFA500'.")
    font_color: Optional[str] = Field(default=None, alias="fontColor", description="Color de la fuente del texto sobre la banda en formato hexadecimal. Ejemplo: '#FFFFFF'.")
    base64_logo: Optional[str] = Field(default=None, alias="base64Logo", description="Logotipo en formato base64 que se mostrará en el PDF.")

    model_config = ConfigDict(populate_by_name=True)

class FileResponse(BaseDto):
    """Modelo de respuesta para la generación de PDF o recuperación de XML."""
    base64_file: Optional[str] = Field(default=None, alias="base64File", description="Contenido del archivo en formato base64.")
    file_name: Optional[str] = Field(default=None, alias="fileName", description="Nombre del archivo generado.")
    file_extension: Optional[str] = Field(default=None, alias="fileExtension", description="Extensión del archivo. Ejemplo: '.pdf'.")

    model_config = ConfigDict(populate_by_name=True)


class SendInvoiceRequest(BaseDto):
    """Modelo para el envío de facturas por correo electrónico."""
    invoice_id: str = Field(default=..., alias="invoiceId", description="ID de la factura para la cual se enviará el PDF.")
    to_email: str = Field(default=..., alias="toEmail", description="Correo electrónico del destinatario.")
    band_color: Optional[str] = Field(default=None, alias="bandColor", description="Color de la banda del PDF en formato hexadecimal. Ejemplo: '#FFA500'.")
    font_color: Optional[str] = Field(default=None, alias="fontColor", description="Color de la fuente del texto sobre la banda en formato hexadecimal. Ejemplo: '#FFFFFF'.")
    base64_logo: Optional[str] = Field(default=None, alias="base64Logo", description="Logotipo en formato base64 que se mostrará en el PDF.")

    model_config = ConfigDict(populate_by_name=True)


class InvoiceStatusRequest(BaseDto):
    """Modelo para consultar estado de facturas."""
    id: Optional[str] = Field(default=None, description="Id de la factura a consultar")
    issuer_tin: Optional[str] = Field(default=None, alias="issuerTin", description="RFC Emisor la factura")
    recipient_tin: Optional[str] = Field(default=None, alias="recipientTin", description="RFC Receptor de la factura")
    invoice_total: Optional[Decimal] = Field(default=None, alias="invoiceTotal", description="Total de la factura")
    invoice_uuid: Optional[str] = Field(default=None, alias="invoiceUuid", description="Folio fiscal factura a consultar")
    last8_digits_issuer_signature: Optional[str] = Field(default=None, alias="last8DigitsIssuerSignature", description="Últimos ocho caracteres del sello digital del emisor")
    
    model_config = ConfigDict(populate_by_name=True)

class InvoiceStatusResponse(BaseDto):
    """Modelo de respuesta de consulta de estado de facturas."""
    status_code: str = Field(default=..., alias="statusCode", description="Código de estatus retornado por el SAT")
    status: str = Field(default=..., description="Estado actual de la factura. Posibles valores: 'Vigente' | 'Cancelado' | 'No Encontrado'")
    cancelable_status: str = Field(default=..., alias="cancelableStatus", description="Indica si la factura es cancelable. Posibles valores: 'Cancelable con aceptación' | 'No cancelable' | 'Cancelable sin aceptación'")
    cancellation_status: str = Field(default=..., alias="cancellationStatus", description="Detalle del estatus de cancelación")
    efos_validation: str = Field(default=..., alias="efosValidation", description="Codigo que indica si el RFC Emisor se encuentra dentro de la lista negra de EFOS")

    model_config = ConfigDict(populate_by_name=True)
    


class ApiKey(BaseDto):
    """Modelo de clave de autenticación en fiscalapi."""
    
    id: Optional[str] = Field(default=None, alias="id", description="El identificador único de la API key.")
    environment: Optional[str] = Field(default=None, alias="environment", description="El entorno al que pertenece la API key.")
    api_key_value: Optional[str] = Field(default=None, alias="apiKeyValue", description="El API key. Este valor es el que se utiliza para autenticar las solicitudes.")
    person_id: Optional[str] = Field(default=None, alias="personId", description="El identificador único de la persona a la que pertenece la API key.")
    tenant_id: Optional[str] = Field(default=None, alias="tenantId", description="El identificador único del tenant al que pertenece la API key.")
    api_key_status: Optional[int] = Field(default=None, alias="apiKeyStatus", description="El estado de la API key. 0=Revocada, 1=Activa")
    description: Optional[str] = Field(default=None, alias="description", description="Nombre o description de la API key.")
    
    model_config = ConfigDict(populate_by_name=True)
    
    
#Download Models

class DownloadRule(BaseDto):
    """Representa una plantilla para crear solicitudes de descarga de CFDI o metadatos."""
    
    person_id: Optional[str] = Field(default=None, alias="personId", description="ID de la persona asociada.")
    person: Optional[Person] = Field(default=None, description="Información de la persona.")
    tin: Optional[str] = Field(default=None, description="RFC de la regla de descarga.")
    description: Optional[str] = Field(default=None, description="Descripción de la regla.")
    
    # 1 Pendiente, 2 Aprobada, 3 Rechazada, 4 Abandonada
    download_rule_status_id: Optional[str] = Field(default=None, alias="downloadRuleStatusId", description="Estado de la regla de descarga (1 Pendiente, 2 Aprobada, 3 Rechazada, 4 Abandonada).")
    download_rule_status: Optional[CatalogDto] = Field(default=None, alias="downloadRuleStatus", description="Estado de la regla de descarga.")
    
    # CFDI, Metadata
    sat_query_type_id: Optional[str] = Field(default=None, alias="satQueryTypeId", description="Tipo de consulta SAT (CFDI, Metadata).")
    sat_query_type: Optional[CatalogDto] = Field(default=None, alias="satQueryType", description="Tipo de consulta SAT.")
    
    # Emitidos, Recibidos
    download_type_id: Optional[str] = Field(default=None, alias="downloadTypeId", description="Tipo de descarga (Emitidos, Recibidos).")
    download_type: Optional[CatalogDto] = Field(default=None, alias="downloadType", description="Tipo de descarga.")
    
    # Vigente, Cancelado
    sat_invoice_status_id: Optional[str] = Field(default=None, alias="satInvoiceStatusId", description="Estado del comprobante SAT (Vigente, Cancelado).")
    sat_invoice_status: Optional[CatalogDto] = Field(default=None, alias="satInvoiceStatus", description="Estado del comprobante SAT.")
    tenant_id: Optional[str] = Field(default=None, alias="tenantId", description="ID del tenant al que pertenece la regla de descarga. Solo lectura.")

    model_config = ConfigDict(
        populate_by_name=True
    )
    
    
class DownloadRequest(BaseDto):
    """Representa una solicitud de descarga de CFDI o metadatos del SAT."""
    
    consecutive: Optional[int] = Field(default=None, description="Consecutivo de la solicitud.")
    sat_request_id: Optional[str] = Field(default=None, alias="satRequestId", description="ID de solicitud SAT utilizado para rastrear la solicitud en el sistema SAT.")
    download_rule_id: Optional[str] = Field(default=None, alias="downloadRuleId", description="ID de la regla asociada con la solicitud.")
    
    download_type_id: Optional[str] = Field(default=None, alias="downloadTypeId", description="ID del tipo de descarga.")
    download_type: Optional[CatalogDto] = Field(default=None, alias="downloadType", description="Tipo de descarga.")
    
    download_request_type_id: Optional[str] = Field(default=None, alias="downloadRequestTypeId", description="ID del tipo de solicitud de descarga.")
    download_request_type: Optional[CatalogDto] = Field(default=None, alias="downloadRequestType", description="Tipo de solicitud de descarga.")
    
    recipient_tin: Optional[str] = Field(default=None, alias="recipientTin", description="RFC del receptor. CFDIs específicos o metadatos del RFC receptor dado.")
    issuer_tin: Optional[str] = Field(default=None, alias="issuerTin", description="RFC del emisor. CFDIs específicos o metadatos del RFC emisor dado.")
    requester_tin: Optional[str] = Field(default=None, alias="requesterTin", description="RFC quien está solicitando la consulta.")
    
    start_date: Optional[datetime] = Field(default=None, alias="startDate", description="Fecha inicial para la solicitud asociada.")
    end_date: Optional[datetime] = Field(default=None, alias="endDate", description="Fecha final para la solicitud asociada.")
    
    sat_query_type_id: Optional[str] = Field(default=None, alias="satQueryTypeId", description="Tipo de solicitud para la petición. CFDI o Metadata.")
    sat_query_type: Optional[CatalogDto] = Field(default=None, alias="satQueryType", description="Tipo de consulta SAT.")
    
    sat_invoice_type_id: Optional[str] = Field(default=None, alias="satInvoiceTypeId", description="Tipo de factura específico a solicitar. Ingreso, Egreso, Traslado, Nómina, Pago, Todos.")
    sat_invoice_type: Optional[CatalogDto] = Field(default=None, alias="satInvoiceType", description="Tipo de comprobante SAT.")
    
    sat_invoice_status_id: Optional[str] = Field(default=None, alias="satInvoiceStatusId", description="Estado de los CFDIs a solicitar.")
    sat_invoice_status: Optional[CatalogDto] = Field(default=None, alias="satInvoiceStatus", description="Estado del comprobante SAT.")
    
    sat_invoice_complement_id: Optional[str] = Field(default=None, alias="satInvoiceComplementId", description="Complementos de CFDIs para la solicitud.")
    sat_invoice_complement: Optional[CatalogDto] = Field(default=None, alias="satInvoiceComplement", description="Complemento del comprobante SAT.")
    
    sat_request_status_id: Optional[str] = Field(default=None, alias="satRequestStatusId", description="Estado actual de la solicitud. DESCONOCIDO, ACEPTADA, EN PROCESO, TERMINADA, ERROR, RECHAZADA, VENCIDA.")
    sat_request_status: Optional[CatalogDto] = Field(default=None, alias="satRequestStatus", description="Estado de la solicitud SAT.")
    sat_status_code: Optional[str] = Field(default=None, alias="satStatusCode", description="Código (CodEstatus) de la última respuesta del SAT, a la solicitud o a su verificación.")
    sat_message: Optional[str] = Field(default=None, alias="satMessage", description="Mensaje de la última respuesta del SAT, a la solicitud o a su verificación.")
    
    download_request_status_id: Optional[str] = Field(default=None, alias="downloadRequestStatusId", description="ID del estado de la solicitud de Fiscalapi.")
    download_request_status: Optional[CatalogDto] = Field(default=None, alias="downloadRequestStatus", description="Estado de la solicitud de descarga Fiscalapi.")
    
    last_attempt_date: Optional[datetime] = Field(default=None, alias="lastAttemptDate", description="Fecha del último intento para la solicitud asociada.")
    # Obsoleto: el API ya no devuelve nextAttemptDate (siempre era null). Se eliminará en una versión mayor.
    next_attempt_date: Optional[datetime] = Field(default=None, alias="nextAttemptDate", description="Obsoleto: el API ya no lo devuelve; siempre era null porque Fiscalapi no programa un siguiente intento por solicitud. Se eliminará en una versión mayor; use last_attempt_date.")
    
    invoice_count: Optional[int] = Field(default=None, alias="invoiceCount", description="Número de CFDIs encontrados para la solicitud cuando la solicitud ha terminado.")
    package_ids: Optional[list[str]] = Field(default_factory=list, alias="packageIds", description="Lista de IDs de paquetes disponibles para descarga cuando la solicitud ha terminado.")
    is_ready_to_download: Optional[bool] = Field(default=None, alias="isReadyToDownload", description="Indica si la solicitud está lista para descarga, se vuelve verdadero cuando la solicitud ha terminado y los paquetes están disponibles.")
    retries_count: Optional[int] = Field(default=None, alias="retriesCount", description="Número total de reintentos realizados para esta solicitud a través de todas las re-presentaciones.")
    tenant_id: Optional[str] = Field(default=None, alias="tenantId", description="ID del tenant al que pertenece la solicitud de descarga. Solo lectura.")

    model_config = ConfigDict(populate_by_name=True)


class MetadataItem(BaseDto):
    """Representa un elemento de metadatos de CFDI."""
    
    invoice_uuid: Optional[str] = Field(default=None, alias="invoiceUuid", description="Folio de la factura - UUID.")
    issuer_tin: Optional[str] = Field(default=None, alias="issuerTin", description="RFC del emisor del comprobante.")
    issuer_name: Optional[str] = Field(default=None, alias="issuerName", description="Nombre o razón social del emisor.")
    recipient_tin: Optional[str] = Field(default=None, alias="recipientTin", description="RFC del receptor del comprobante.")
    recipient_name: Optional[str] = Field(default=None, alias="recipientName", description="Nombre o razón social del receptor.")
    pac_tin: Optional[str] = Field(default=None, alias="pacTin", description="RFC del Proveedor Autorizado de Certificación (PAC).")
    invoice_date: Optional[datetime] = Field(default=None, alias="invoiceDate", description="Fecha y hora de emisión del comprobante.")
    sat_certification_date: Optional[datetime] = Field(default=None, alias="satCertificationDate", description="Fecha y hora de certificación por el SAT.")
    amount: Optional[Decimal] = Field(default=None, description="Monto total del comprobante.")
    invoice_type: Optional[str] = Field(default=None, alias="invoiceType", description="Tipo de comprobante (I = Ingreso, E = Egreso, T = Traslado, N = Nómina, P = Pago).")
    status: Optional[int] = Field(default=None, description="Estatus del comprobante (1 = Vigente, 0 = Cancelado).")
    cancellation_date: Optional[datetime] = Field(default=None, alias="cancellationDate", description="Fecha de cancelación del comprobante (si aplica).")
    download_package_id: Optional[str] = Field(default=None, alias="downloadPackageId", description="ID del paquete de descarga.")
    download_request_id: Optional[str] = Field(default=None, alias="downloadRequestId", description="ID de la solicitud de descarga.")

    model_config = ConfigDict(populate_by_name=True)
    
    
class XmlGlobalInformation(BaseDto):
    """Información global del CFDI (para CFDI globales)."""
    
    periodicity: Optional[str] = Field(default=None, description="Periodicidad del CFDI global.")
    month: Optional[str] = Field(default=None, description="Mes del CFDI global.")
    year: Optional[int] = Field(default=None, description="Año del CFDI global.")

    model_config = ConfigDict(populate_by_name=True)


class XmlIssuer(BaseDto):
    """Información del emisor del CFDI."""
    
    tin: Optional[str] = Field(default=None, description="RFC del emisor.")
    legal_name: Optional[str] = Field(default=None, alias="legalName", description="Razón social del emisor.")
    tax_regime: Optional[str] = Field(default=None, alias="taxRegime", description="Régimen fiscal del emisor.")

    model_config = ConfigDict(populate_by_name=True)


class XmlRecipient(BaseDto):
    """Información del receptor del CFDI."""
    
    tin: Optional[str] = Field(default=None, description="RFC del receptor.")
    legal_name: Optional[str] = Field(default=None, alias="legalName", description="Razón social del receptor.")
    zip_code: Optional[str] = Field(default=None, alias="zipCode", description="Código postal del receptor.")
    tax_regime: Optional[str] = Field(default=None, alias="taxRegime", description="Régimen fiscal del receptor.")
    cfdi_use: Optional[str] = Field(default=None, alias="cfdiUse", description="Uso del CFDI.")
    foreign_tax_id: Optional[str] = Field(default=None, alias="foreignTaxId", description="ID fiscal extranjero.")
    fiscal_residence: Optional[str] = Field(default=None, alias="fiscalResidence", description="Residencia fiscal.")

    model_config = ConfigDict(populate_by_name=True)


class XmlRelated(BaseDto):
    """Información sobre facturas relacionadas del CFDI (CFDI relacionados)."""
    
    xml_id: Optional[str] = Field(default=None, alias="xmlId", description="ID del XML.")
    relationship_type: Optional[str] = Field(default=None, alias="relationshipType", description="Tipo de relación.")
    cfdi_uuid: Optional[str] = Field(default=None, alias="cfdiUuid", description="UUID del CFDI relacionado.")

    model_config = ConfigDict(populate_by_name=True)


class XmlTax(BaseDto):
    """Información de los impuestos del CFDI."""
    
    base: Optional[Decimal] = Field(default=None, description="Base del impuesto.")
    tax: Optional[str] = Field(default=None, description="Impuesto.")
    tax_type: Optional[str] = Field(default=None, alias="taxType", description="Tipo de impuesto.")
    rate: Optional[Decimal] = Field(default=None, description="Tasa del impuesto.")
    amount: Optional[Decimal] = Field(default=None, description="Monto del impuesto.")
    tax_flag: Optional[str] = Field(default=None, alias="taxFlag", description="Bandera del impuesto.")
    xml_id: Optional[str] = Field(default=None, alias="xmlId", description="ID del XML.")

    model_config = ConfigDict(populate_by_name=True)


class XmlItemCustomsInformation(BaseDto):
    """Información aduanera de los conceptos del CFDI."""
    
    xml_item_id: Optional[str] = Field(default=None, alias="xmlItemId", description="ID del concepto XML.")
    customs_document_number: Optional[str] = Field(default=None, alias="customsDocumentNumber", description="Número de documento aduanero.")

    model_config = ConfigDict(populate_by_name=True)


class XmlItemPropertyAccount(BaseDto):
    """Cuenta predial de los conceptos del CFDI."""
    
    xml_item_id: Optional[str] = Field(default=None, alias="xmlItemId", description="ID del concepto XML.")
    property_account_number: Optional[str] = Field(default=None, alias="propertyAccountNumber", description="Número de cuenta predial.")

    model_config = ConfigDict(populate_by_name=True)


class XmlItemTax(BaseDto):
    """Impuestos de los conceptos del CFDI."""
    
    base: Optional[Decimal] = Field(default=None, description="Base del impuesto.")
    tax: Optional[str] = Field(default=None, description="Impuesto.")
    tax_type: Optional[str] = Field(default=None, alias="taxType", description="Tipo de impuesto.")
    rate: Optional[Decimal] = Field(default=None, description="Tasa del impuesto.")
    amount: Optional[Decimal] = Field(default=None, description="Monto del impuesto.")
    tax_flag: Optional[str] = Field(default=None, alias="taxFlag", description="Bandera del impuesto.")
    xml_item_id: Optional[str] = Field(default=None, alias="xmlItemId", description="ID del concepto XML.")

    model_config = ConfigDict(populate_by_name=True)


class XmlItem(BaseDto):
    """Información de los conceptos del CFDI."""
    
    xml_id: Optional[str] = Field(default=None, alias="xmlId", description="ID del XML.")
    item_code: Optional[str] = Field(default=None, alias="itemCode", description="Código del producto/servicio.")
    sku: Optional[str] = Field(default=None, description="SKU del producto.")
    quantity: Optional[Decimal] = Field(default=None, description="Cantidad.")
    unit_measurement: Optional[str] = Field(default=None, alias="unitMeasurement", description="Unidad de medida.")
    description: Optional[str] = Field(default=None, description="Descripción del concepto.")
    unit_price: Optional[Decimal] = Field(default=None, alias="unitPrice", description="Precio unitario.")
    amount: Optional[Decimal] = Field(default=None, description="Importe.")
    discount: Optional[Decimal] = Field(default=None, description="Descuento.")
    tax_object: Optional[str] = Field(default=None, alias="taxObject", description="Objeto de impuesto.")
    third_party_account: Optional[str] = Field(default=None, alias="thirdPartyAccount", description="Cuenta de terceros.")
    
    xml_item_customs_information: Optional[list[XmlItemCustomsInformation]] = Field(
        default_factory=list, 
        alias="xmlItemCustomsInformation", 
        description="Información aduanera del concepto."
    )
    xml_item_property_accounts: Optional[list[XmlItemPropertyAccount]] = Field(
        default_factory=list, 
        alias="xmlItemPropertyAccounts", 
        description="Cuentas prediales del concepto."
    )
    taxes: Optional[list[XmlItemTax]] = Field(default_factory=list, description="Impuestos del concepto.")

    model_config = ConfigDict(populate_by_name=True)


class XmlComplement(BaseDto):
    """Información de los complementos del CFDI."""
    
    complement_name: Optional[str] = Field(default=None, alias="complementName", description="Nombre del complemento.")
    base64_complement_value: Optional[str] = Field(default=None, alias="base64ComplementValue", description="Valor del complemento en base64.")
    xml_id: Optional[str] = Field(default=None, alias="xmlId", description="ID del XML.")

    model_config = ConfigDict(populate_by_name=True)


class Xml(BaseDto):
    """Representa el XML de un CFDI (Comprobante Fiscal Digital por Internet) descargado desde el SAT."""
    
    # Regla de descarga
    download_request_id: Optional[str] = Field(default=None, alias="downloadRequestId", description="ID de la solicitud de descarga.")
    
    # Version del CFDI
    version: Optional[str] = Field(default=None, description="Versión del CFDI.")
    
    # Serie
    series: Optional[str] = Field(default=None, description="Serie del CFDI.")
    
    # Folio
    number: Optional[str] = Field(default=None, description="Folio del CFDI.")
    
    # Fecha de emisión del CFDI
    date: Optional[datetime] = Field(default=None, description="Fecha de emisión del CFDI.")
    
    # Codigo de la forma de pago
    payment_form: Optional[str] = Field(default=None, alias="paymentForm", description="Código de la forma de pago.")
    
    # Codigo del método de pago
    payment_method: Optional[str] = Field(default=None, alias="paymentMethod", description="Código del método de pago.")
    
    # Numero de certificado del emisor
    certificate_number: Optional[str] = Field(default=None, alias="certificateNumber", description="Número de certificado del emisor.")
    
    # Condiciones de pago
    payment_conditions: Optional[str] = Field(default=None, alias="paymentConditions", description="Condiciones de pago.")
    
    # Subtotal del CFDI
    sub_total: Optional[Decimal] = Field(default=None, alias="subTotal", description="Subtotal del CFDI.")
    
    # Descuento aplicado al CFDI
    discount: Optional[Decimal] = Field(default=None, description="Descuento aplicado al CFDI.")
    
    # Codigo de la moneda del CFDI
    currency: Optional[str] = Field(default=None, description="Código de la moneda del CFDI.")
    
    # Tipo de cambio del CFDI (si aplica)
    exchange_rate: Optional[Decimal] = Field(default=None, alias="exchangeRate", description="Tipo de cambio del CFDI (si aplica).")
    
    # Total del CFDI
    total: Optional[Decimal] = Field(default=None, description="Total del CFDI.")
    
    # Tipo de comprobante (I = Ingreso, E = Egreso, T = Traslado, N = Nómina, P = Pago)
    invoice_type: Optional[str] = Field(default=None, alias="invoiceType", description="Tipo de comprobante (I = Ingreso, E = Egreso, T = Traslado, N = Nómina, P = Pago).")
    
    # Codigo de exportación (si aplica)
    export: Optional[str] = Field(default=None, description="Código de exportación (si aplica).")
    
    # Lugar de expedición del CFDI
    expedition_zip_code: Optional[str] = Field(default=None, alias="expeditionZipCode", description="Lugar de expedición del CFDI.")
    
    # Confirmacion si aplica
    confirmation: Optional[str] = Field(default=None, description="Confirmación si aplica.")
    
    # Total impuestos retenidos
    total_withheld_taxes: Optional[Decimal] = Field(default=None, alias="totalWithheldTaxes", description="Total impuestos retenidos.")
    
    # Total impuestos trasladados
    total_transferred_taxes: Optional[Decimal] = Field(default=None, alias="totalTransferredTaxes", description="Total impuestos trasladados.")
    
    # Información global del CFDI (para CFDI globales)
    xml_global_information: Optional[XmlGlobalInformation] = Field(default=None, alias="xmlGlobalInformation", description="Información global del CFDI (para CFDI globales).")
    
    # Información de impuestos del CFDI
    taxes: Optional[list[XmlTax]] = Field(default_factory=list, description="Información de impuestos del CFDI.")
    
    # Información sobre facturas relacionada del CFDI (CFDI relacionados)
    xml_related: Optional[list[XmlRelated]] = Field(default_factory=list, alias="xmlRelated", description="Información sobre facturas relacionadas del CFDI (CFDI relacionados).")
    
    # Información del emisor del CFDI
    xml_issuer: Optional[XmlIssuer] = Field(default=None, alias="xmlIssuer", description="Información del emisor del CFDI.")
    
    # Información del receptor del CFDI
    xml_recipient: Optional[XmlRecipient] = Field(default=None, alias="xmlRecipient", description="Información del receptor del CFDI.")
    
    # Información de los conceptos del CFDI
    xml_items: Optional[list[XmlItem]] = Field(default_factory=list, alias="xmlItems", description="Información de los conceptos del CFDI.")
    
    # Información de los complementos del CFDI
    xml_complements: Optional[list[XmlComplement]] = Field(default_factory=list, alias="xmlComplements", description="Información de los complementos del CFDI.")
    
    # Xml crudo en base64
    base64_content: Optional[str] = Field(default=None, alias="base64Content", description="XML crudo en base64.")

    model_config = ConfigDict(populate_by_name=True)


# Stamp models

class CreditType(IntEnum):
    """Tipo de crédito de una transacción de timbres.

    Los saldos nunca se mezclan: STAMP afecta ``Person.available_balance``, VALIDATION afecta
    ``Person.available_validation_balance`` y TICKET afecta el saldo de tipo TICKET en ``Person.balances``.
    """

    STAMP = 1
    VALIDATION = 2
    TICKET = 3


class StampTransactionType(IntEnum):
    """Tipo de movimiento en el ledger de timbres."""

    PURCHASE = 1
    TRANSFER = 2
    CONSUMPTION = 3
    AUTO_INVOICE = 4
    ROLLBACK = 5


class StampTransactionStatus(IntEnum):
    """Estado de un movimiento en el ledger de timbres."""

    COMPLETED = 1
    CANCELLED = 2
    ROLLED_BACK = 3


class UserLookupDto(BaseDto):
    """Lookup DTO for user/person references in stamp transactions."""
    tin: Optional[str] = Field(default=None, alias="tin", description="RFC del usuario.")
    legal_name: Optional[str] = Field(default=None, alias="legalName", description="Razón social del usuario.")
    tenant_id: Optional[str] = Field(default=None, alias="tenantId", description="ID del tenant al que pertenece la persona. Solo lectura.")

    model_config = ConfigDict(populate_by_name=True)


class StampTransaction(BaseDto):
    """Stamp transaction model representing stamp transfers/withdrawals."""
    consecutive: Optional[int] = Field(default=None, alias="consecutive", description="Consecutivo de la transacción.")
    from_person: Optional[UserLookupDto] = Field(default=None, alias="fromPerson", description="Persona origen de la transferencia.")
    to_person: Optional[UserLookupDto] = Field(default=None, alias="toPerson", description="Persona destino de la transferencia.")
    amount: Optional[int] = Field(default=None, alias="amount", description="Cantidad de timbres transferidos.")
    transaction_type: Optional[int] = Field(default=None, alias="transactionType", description="Tipo de transacción.")
    transaction_status: Optional[int] = Field(default=None, alias="transactionStatus", description="Estado de la transacción.")
    reference_id: Optional[str] = Field(default=None, alias="referenceId", description="ID de referencia de la transacción.")
    comments: Optional[str] = Field(default=None, alias="comments", description="Comentarios de la transacción.")
    # left_to_right: un tipo conocido llega como miembro de CreditType y uno que este SDK todavía no conoce
    # conserva su número (int) en lugar de lanzar ValidationError y perder la respuesta completa.
    credit_type: Optional[Union[CreditType, int]] = Field(default=None, alias="creditType", union_mode="left_to_right", description="Tipo de crédito que mueve la transacción: timbres, créditos de validación o créditos de ticket. Un tipo que este SDK no conoce conserva su número (int).")

    model_config = ConfigDict(populate_by_name=True)


class StampTransactionParams(BaseModel):
    """Request parameters for stamp transfer/withdraw operations."""
    from_person_id: str = Field(default=..., alias="fromPersonId", description="ID de la persona origen.")
    to_person_id: str = Field(default=..., alias="toPersonId", description="ID de la persona destino.")
    amount: int = Field(default=..., alias="amount", description="Cantidad de timbres a transferir.")
    comments: Optional[str] = Field(default=None, alias="comments", description="Comentarios de la transferencia.")
    credit_type: CreditType = Field(default=CreditType.STAMP, alias="creditType", description="Tipo de crédito a transferir: STAMP (timbres, por defecto), VALIDATION (créditos de validación SAT) o TICKET (créditos de ticket).")

    model_config = ConfigDict(populate_by_name=True)

# Report Rule Models

class ReportRule(BaseDto):
    """Regla de reporte: el logo, los colores y los reportes con que se genera el PDF de los CFDI de un RFC emisor."""

    tin: Optional[str] = Field(default=None, description="RFC del emisor cuyos PDF usan la regla. Sin RFC, la regla es la general de la cuenta.")
    base64_logo: Optional[str] = Field(default=None, alias="base64Logo", description="Logo del PDF: imagen PNG o JPEG en base64, sin el prefijo data:, de máximo 1 MB.")
    band_color: Optional[str] = Field(default=None, alias="bandColor", description="Color de las bandas del PDF, en formato #RRGGBB.")
    font_color: Optional[str] = Field(default=None, alias="fontColor", description="Color del texto sobre las bandas del PDF, en formato #RRGGBB.")
    income_report_id: Optional[str] = Field(default=None, alias="incomeReportId", description="Id del reporte de los CFDI de ingreso (I). Opcional al crear: sin él se usa el reporte del sistema.")
    credit_note_report_id: Optional[str] = Field(default=None, alias="creditNoteReportId", description="Id del reporte de los CFDI de egreso (E). Opcional al crear: sin él se usa el reporte del sistema.")
    payment_report_id: Optional[str] = Field(default=None, alias="paymentReportId", description="Id del reporte de los CFDI de pago (P). Opcional al crear: sin él se usa el reporte del sistema.")
    payroll_report_id: Optional[str] = Field(default=None, alias="payrollReportId", description="Id del reporte de los CFDI de nómina (N). Opcional al crear: sin él se usa el reporte del sistema.")
    transportation_report_id: Optional[str] = Field(default=None, alias="transportationReportId", description="Id del reporte de los CFDI de traslado (T). Opcional al crear: sin él se usa el reporte del sistema.")
    tenant_id: Optional[str] = Field(default=None, alias="tenantId", description="ID del tenant al que pertenece la regla de reporte. Solo lectura.")

    model_config = ConfigDict(populate_by_name=True)


class Report(BaseDto):
    """Reporte que puede usar una regla de reporte en sus campos de id de reporte."""

    description: Optional[str] = Field(default=None, description="Descripción del reporte.")
    category: Optional[str] = Field(default=None, description="System: reporte del sistema, disponible en todos los tenants. Custom: reporte personalizado del tenant.")

    model_config = ConfigDict(populate_by_name=True)
