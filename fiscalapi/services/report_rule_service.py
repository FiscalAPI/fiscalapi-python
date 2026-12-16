from urllib.parse import quote

from fiscalapi.models.common_models import ApiResponse
from fiscalapi.models.fiscalapi_models import ReportRule
from fiscalapi.services.base_service import BaseService


class ReportRuleService(BaseService):
    """Servicio para gestionar reglas de reporte: el logo y los colores del PDF de los CFDI."""

    def get_list(self) -> ApiResponse[list[ReportRule]]:
        """
        Obtiene todas las reglas de reporte de la cuenta, sin paginar.

        Returns:
            ApiResponse[list[ReportRule]]: Reglas de reporte de la cuenta
        """
        endpoint = "reportrules"
        return self.send_request("GET", endpoint, list[ReportRule])

    def get_by_id(self, report_rule_id: str) -> ApiResponse[ReportRule]:
        """
        Obtiene una regla de reporte por su id.

        Args:
            report_rule_id (str): Id de la regla de reporte
        Returns:
            ApiResponse[ReportRule]: Regla de reporte
        Raises:
            ValueError: Si report_rule_id está vacío.
        """
        self._ensure_report_rule_id(report_rule_id)
        endpoint = self._report_rule_endpoint(report_rule_id)
        return self.send_request("GET", endpoint, ReportRule)

    def create(self, report_rule: ReportRule) -> ApiResponse[str]:
        """
        Crea una regla de reporte.

        Args:
            report_rule (ReportRule): Regla con el logo, los colores y, opcionalmente, el RFC y los ids de reporte
        Returns:
            ApiResponse[str]: Id de la regla creada
        Raises:
            ValueError: Si report_rule es None.
        """
        self._ensure_report_rule(report_rule)
        endpoint = "reportrules"
        return self.send_request("POST", endpoint, str, payload=report_rule)

    def update(self, report_rule_id: str, report_rule: ReportRule) -> ApiResponse[bool]:
        """
        Reemplaza una regla de reporte. El id del cuerpo es el de la ruta, porque el back exige que coincidan.

        Args:
            report_rule_id (str): Id de la regla de reporte
            report_rule (ReportRule): Regla con todos sus campos obligatorios
        Returns:
            ApiResponse[bool]: True si la regla se actualizó
        Raises:
            ValueError: Si report_rule_id está vacío o report_rule es None.
        """
        self._ensure_report_rule_id(report_rule_id)
        self._ensure_report_rule(report_rule)
        endpoint = self._report_rule_endpoint(report_rule_id)
        body = report_rule.model_copy(update={"id": report_rule_id})
        return self.send_request("PUT", endpoint, bool, payload=body)

    def delete(self, report_rule_id: str) -> ApiResponse[bool]:
        """
        Elimina una regla de reporte de forma definitiva.

        Args:
            report_rule_id (str): Id de la regla de reporte
        Returns:
            ApiResponse[bool]: True si la regla se eliminó
        Raises:
            ValueError: Si report_rule_id está vacío.
        """
        self._ensure_report_rule_id(report_rule_id)
        endpoint = self._report_rule_endpoint(report_rule_id)
        return self.send_request("DELETE", endpoint, bool)

    @staticmethod
    def _report_rule_endpoint(report_rule_id: str) -> str:
        """Escapa el id para que un "/" o ".." no saque la petición del recurso: requests normaliza "../"."""
        return f"reportrules/{quote(str(report_rule_id), safe='')}"

    @staticmethod
    def _ensure_report_rule_id(report_rule_id: str) -> None:
        """Evita que un id vacío llegue a la lista (GET) o a la colección (PUT, DELETE)."""
        if not report_rule_id or not report_rule_id.strip():
            raise ValueError("Se requiere el id de la regla de reporte.")

    @staticmethod
    def _ensure_report_rule(report_rule: ReportRule) -> None:
        """Rechaza una regla ausente antes de serializar el cuerpo."""
        if report_rule is None:
            raise ValueError("Se requiere la regla de reporte.")
