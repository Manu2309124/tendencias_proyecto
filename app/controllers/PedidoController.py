from flask import Blueprint, request, jsonify
from app.modelo.domain.service.Crear_pedido import crear_pedido

pedido_bp = Blueprint('pedido', __name__)

@pedido_bp.route('/pedido', methods=['POST'])
def crear():
    """
    Endpoint para crear un pedido.
    Recibe un JSON con los datos del pedido y devuelve el pedido creado.
    """
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No se proporcionaron datos'}), 400

    try:
        pedido = crear_pedido(data)
        return jsonify({
            'id': pedido.id,
            'cliente': pedido.cliente_nombre,
            'total': pedido.total,
            'items': [
                {
                    'producto': item.producto,
                    'cantidad': item.cantidad,
                    'precio_base': item.precio_base,
                    'extras': item.extras,
                    'precio_final': item.precio_final
                } for item in pedido.items
            ]
        }), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500