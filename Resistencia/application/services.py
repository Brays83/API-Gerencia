from Resistencia.domain import entities
from Resistencia.domain.services import CalculadoraService

class ResistenciaAppService:
    def __init__(self):
        self.domain_service = CalculadoraService()

    def procesar_calculo(self, datos_dict):
        # 1. Convertir diccionario a Entidad de Dominio
        try:
            acero = entities.Acero( 
            tipo=float(datos_dict['tipo_acero']),
            temperatura=float(datos_dict['temperatura']),
            reduccion=float(datos_dict['reduccion']))
        except (KeyError, ValueError):
            raise ValueError("Datos incompletos o incorrectos")

        # 2. Usar lógica de dominio para calcular
        valor_resistencia = self.domain_service.calcular_resistencia(acero)
        clasificacion, color = self.domain_service.obtener_clasificacion(valor_resistencia)

        # 3. Retornar resultado limpio
        return {
            "resistencia": round(valor_resistencia, 2),
            "clasificacion": clasificacion,
            "color_semaforo": color,
            "mensaje": "Cálculo exitoso"
        }