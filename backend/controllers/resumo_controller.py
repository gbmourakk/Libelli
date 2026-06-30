from flask import Blueprint, request, jsonify
from backend.services.resumo_service import ResumoService

resumo_bp = Blueprint('resumo_bp', __name__, url_prefix='/api/resumos')

@resumo_bp.route('', methods=['POST'])
def criar():
    dados = request.json
    try:
        novo = ResumoService.criar_resumo(dados.get('titulo'), dados.get('conteudo'), dados.get('materia_id'))
        return jsonify(novo.to_dict()), 201
    except ValueError as e:
        return jsonify({'erro': str(e)}), 400

@resumo_bp.route('/materia/<int:materia_id>', methods=['GET'])
def listar(materia_id):
    resumos = ResumoService.listar_resumos(materia_id)
    return jsonify([r.to_dict() for r in resumos]), 200

@resumo_bp.route('/<int:id>', methods=['GET'])
def buscar(id):
    try:
        resumo = ResumoService.buscar_resumo(id)
        return jsonify(resumo.to_dict()), 200
    except LookupError as e:
        return jsonify({'erro': str(e)}), 404

@resumo_bp.route('/<int:id>', methods=['PUT'])
def atualizar(id):
    dados = request.json
    try:
        atualizado = ResumoService.atualizar_resumo(id, dados.get('titulo'), dados.get('conteudo'))
        return jsonify(atualizado.to_dict()), 200
    except LookupError as e:
        return jsonify({'erro': str(e)}), 404

@resumo_bp.route('/<int:id>', methods=['DELETE'])
def excluir(id):
    try:
        ResumoService.excluir_resumo(id)
        return jsonify({'mensagem': 'Resumo excluído com sucesso!'}), 200
    except LookupError as e:
        return jsonify({'erro': str(e)}), 404