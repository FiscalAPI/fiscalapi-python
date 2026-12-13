from typing import Optional

from fiscalapi.models.common_models import ApiResponse
from fiscalapi.models.manifest_models import SignManifestRequest, SignManifestResponse
from fiscalapi.services.base_service import IDEMPOTENCY_KEY_HEADER, BaseService


class ManifestService(BaseService):
    """Servicio para firmar cartas manifiesto con la FIEL del contribuyente."""

    def sign(self, request: SignManifestRequest, idempotency_key: Optional[str] = None) -> ApiResponse[SignManifestResponse]:
        """Firma la carta manifiesto con la FIEL del contribuyente. POST /api/v4/manifests

        base64_file de la respuesta es el acuse del primer manifiesto que devuelve el PAC.

        Con idempotency_key (1 a 64 caracteres ASCII visibles, sin espacios) se envía el header Idempotency-Key:
        repetir la llave de idempotencia con la misma petición en 24 h devuelve la respuesta original, con el header
        Idempotent-Replayed: true, sin firmar otra vez, también si fue un 404, un 409 o un 502; con otra petición
        responde 422, y mientras la original sigue en proceso, 409. Para reenviar después de un error, usa una llave
        nueva. Sin llave de idempotencia el header no se envía.

        Args:
            request: Certificado (.cer), llave privada (.key) y contraseña de la FIEL, en base64.
            idempotency_key: Valor del header Idempotency-Key, o None para no enviarlo.

        Returns:
            ApiResponse con el acuse firmado de la carta manifiesto.
        """
        endpoint = "manifests"
        headers = {} if idempotency_key is None else {IDEMPOTENCY_KEY_HEADER: idempotency_key}
        return self.send_request("POST", endpoint, SignManifestResponse, payload=request, headers=headers)
