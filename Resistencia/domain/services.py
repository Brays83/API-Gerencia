class CalculadoraService:
    def __init__(self):
        # [cite_start]Coeficientes del modelo [cite: 176-179]
        self.beta0 = 120.0
        self.beta1 = 5.3
        self.beta2 = 0.2
        self.beta3 = -0.8

    def calcular_resistencia(self, acero):
        # [cite_start]Ecuación de Regresión [cite: 88, 181]
        resistencia = (self.beta0 + 
                       (self.beta1 * acero.tipo) + 
                       (self.beta2 * acero.temperatura) + 
                       (self.beta3 * acero.reduccion))
        return resistencia

    def obtener_clasificacion(self, resistencia):
        # [cite_start]Lógica del semáforo [cite: 246-248, 514-520]
        if resistencia < 400:
            return "BAJA", "red"
        elif 400 <= resistencia < 600:
            return "MEDIA", "yellow"
        else:
            return "ALTA", "green"