from fiscalapi.models.common_models import ApiResponse
from fiscalapi.models.fiscalapi_models import Report
from fiscalapi.services.base_service import BaseService


class ReportService(BaseService):
    """Servicio de consulta de los reportes que pueden usar las reglas de reporte."""

    def get_list(self) -> ApiResponse[list[Report]]:
        """
        Obtiene los reportes disponibles: primero los del sistema y después los personalizados de la cuenta.

        Returns:
            ApiResponse[list[Report]]: Reportes disponibles para las reglas de reporte
        """
        endpoint = "reports"
        return self.send_request("GET", endpoint, list[Report])
