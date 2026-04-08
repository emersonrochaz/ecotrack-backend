from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from flasgger import Swagger

app = Flask(__name__)
CORS(app)
Swagger(app)

# Configuração do SQLite (Requisito de Persistência) [cite: 14]
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///industria.db'
db = SQLAlchemy(app)

class Ativo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    setor = db.Column(db.String(50)) # Criatividade: Atributo extra 
    status = db.Column(db.String(20), default="Operacional")

with app.app_context():
    db.create_all()

@app.route('/ativos', methods=['GET'])
def get_ativos():
    """Lista todos os ativos industriais
    ---
    responses:
      200:
        description: Lista de máquinas
    """
    ativos = Ativo.query.all()
    return jsonify([{'id': a.id, 'nome': a.nome, 'setor': a.setor, 'status': a.status} for a in ativos])

@app.route('/ativo', methods=['POST'])
def add_ativo():
    """Adiciona um novo ativo
    ---
    parameters:
      - name: body
        in: body
        required: true
        schema:
          id: Ativo
          properties:
            nome: {type: string}
            setor: {type: string}
    responses:
      201:
        description: Ativo criado
    """
    data = request.json
    novo = Ativo(nome=data['nome'], setor=data.get('setor', 'Geral'))
    db.session.add(novo)
    db.session.commit()
    return jsonify({'message': 'Ativo criado'}), 201

@app.route('/ativo/<int:id>', methods=['PUT'])
def update_ativo(id):
    """Atualiza o status da máquina
    ---
    parameters:
      - name: id
        in: path
        type: integer
    responses:
      200:
        description: Ativo atualizado
    """
    ativo = Ativo.query.get_or_404(id)
    ativo.status = "Manutenção" if ativo.status == "Operacional" else "Operacional"
    db.session.commit()
    return jsonify({'message': 'Status alterado'})

@app.route('/ativo/<int:id>', methods=['DELETE'])
def delete_ativo(id):
    """Remove uma máquina do sistema
    ---
    parameters:
      - name: id
        in: path
        type: integer
    responses:
      200:
        description: Ativo removido
    """
    ativo = Ativo.query.get_or_404(id)
    db.session.delete(ativo)
    db.session.commit()
    return jsonify({'message': 'Ativo removido'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)