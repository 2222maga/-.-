from flask import Blueprint, request, jsonify
import logging

api_bp = Blueprint('api', __name__)

@api_bp.route('/api/contact', methods=['POST'])
def api_contact():
    data = request.get_json()
    name = data.get('name')
    message = data.get('message')
    if not name or not message:
        return jsonify({'error': 'Заполните поля'}), 400
    logging.info(f"API сообщение от {name}: {message}")
    return jsonify({'success': True, 'msg': 'Спасибо! Кузнец свяжется c вами'})
