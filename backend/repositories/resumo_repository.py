from app import db
from backend.models.resumo_model import ResumoModel

class ResumoRepository:
    
    @staticmethod
    def salvar(resumo):
        db.session.add(resumo)
        db.session.commit()
        return resumo

    @staticmethod
    def buscar_por_id(id):
        return ResumoModel.query.get(id)

    @staticmethod
    def listar_por_materia(materia_id):
        return ResumoModel.query.filter_by(materia_id=materia_id).all()

    @staticmethod
    def deletar(resumo):
        db.session.delete(resumo)
        db.session.commit()