"""
Excepción personalizada para errores en la gestión de citas.

[HU-08] Validación de disponibilidad
[HU-09] Validación de especialidades
"""


class CitaException(Exception):
    """
    Excepción lanzada cuando ocurre un error en la gestión de citas.

    Se utiliza para errores de negocio como:
    - Validación de fechas pasadas
    - Conflictos de disponibilidad
    - Incompatibilidad de especialidades
    - Errores en persistencia CSV
    """

    def __init__(self, message: str):
        """
        Inicializa la excepción con un mensaje descriptivo.

        Args:
            message: Mensaje de error
        """
        super().__init__(message)
        self.message = message

    def __str__(self) -> str:
        return f"CitaException: {self.message}"

    def __repr__(self) -> str:
        return f"CitaException(message='{self.message}')"