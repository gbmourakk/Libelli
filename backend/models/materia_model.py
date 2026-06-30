from app import db # Considerando que o db foi instanciado no app principal

class MateriaModel(db.Model):
    __tablename__ = 'materias'
    
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nome = db.Column(db.String(100), nullable=False)
    usuario_id = db.Column(db.Integer, nullable=False)

    def to_dict(self):
        return {'id': self.id, 'nome': self.nome, 'usuario_id': self.usuario_id}