"""
Paquete de servicios del Sistema de Gestión Hospitalaria.

Este paquete contiene la lógica de negocio:
- CitaException: Excepción personalizada para errores de citas
- CitaService: Interface del servicio de citas (protocolo)
- CitaManager: Implementación del servicio de citas
"""

from .cita_exception import CitaException
from .cita_service import CitaService
from .cita_manager import CitaManager

__all__ = [
    'CitaException',
    'CitaService',
    'CitaManager',
]