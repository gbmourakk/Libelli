from app import db
from backend.models.materia_model import MateriaModel

class MateriaRepository:
    
    @staticmethod
    def salvar(materia):
        db.session.add(materia)
        db.session.commit()
        return materia

    @staticmethod
    def buscar_por_id(id):
        return MateriaModel.query.get(id)

    @staticmethod
    def listar_todas():
        return MateriaModel.query.all()

    @staticmethod
    def deletar(materia):
        db.session.delete(materia)
        db.session.commit()