from flask import Flask, jsonify, request
from presenter import list_people, get_person, create_person, edit_person, remove_person

from flask_cors import CORS

app = Flask(__name__)
CORS(app)  


@app.route('/pessoas', methods=['GET'])
def api_list():
    return jsonify(list_people())

@app.route('/pessoas/<cpf>', methods=['GET'])
def api_get(cpf):
    try:
        return jsonify(get_person(cpf))
    except KeyError:
        return jsonify({'error': 'Não encontrado'}), 404

@app.route('/pessoas', methods=['POST'])
def api_create():
    data = request.get_json()
    try:
        p = create_person(data)
        return jsonify(p), 201
    except ValueError as e:
        return jsonify({'error': str(e)}), 400

@app.route('/pessoas/<cpf>', methods=['PUT'])
def api_update(cpf):
    data = request.get_json()
    try:
        p = edit_person(cpf, data)
        return jsonify(p)
    except KeyError:
        return jsonify({'error': 'Não encontrado'}), 404
    except ValueError as e:
        return jsonify({'error': str(e)}), 400

@app.route('/pessoas/<cpf>', methods=['DELETE'])
def api_delete(cpf):
    try:
        remove_person(cpf)
        return '', 204
    except KeyError:
        return jsonify({'error': 'Não encontrado'}), 404

if __name__ == '__main__':
    app.run(debug=True)
