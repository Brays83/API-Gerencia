from flask import Blueprint, request, jsonify
from Resistencia.application.services import ResistenciaAppService


resistencia_bp = Blueprint('resistencia_bp', __name__)
app_service = ResistenciaAppService()

@resistencia_bp.route('/')
def home():
    return "El motor de cálculo está activo. Usa la ruta /calcular"

@resistencia_bp.route('/calcular', methods=['POST'])
def calcular():
    datos = request.get_json()
    
    try:
        resultado = app_service.procesar_calculo(datos)
        return jsonify(resultado)
    except ValueError as e:
        return jsonify({"error": str(e)}), 400