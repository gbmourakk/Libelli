from backend.models.resumo_model import ResumoModel
from backend.repositories.resumo_repository import ResumoRepository

class ResumoService:
    
    @staticmethod
    def criar_resumo(titulo, conteudo, materia_id):
        if not titulo or not conteudo:
            raise ValueError("Título e conteúdo são obrigatórios.")
        
        # Aqui futuramente entrará o gatilho da chamada da IA do LIBELLI
        novo_resumo = ResumoModel(titulo=titulo, conteudo=conteudo, materia_id=materia_id)
        return ResumoRepository.salvar(novo_resumo)

    @staticmethod
    def listar_resumos(materia_id):
        return ResumoRepository.listar_por_materia(materia_id)

    @staticmethod
    def buscar_resumo(id):
        resumo = ResumoRepository.buscar_por_id(id)
        if not resumo:
            raise LookupError("Resumo não encontrado.")
        return resumo

    @staticmethod
    def atualizar_resumo(id, novo_titulo, novo_conteudo):
        resumo = ResumoRepository.buscar_por_id(id)
        if not resumo:
            raise LookupError("Resumo não encontrado.")
            
        if novo_titulo: resumo.titulo = novo_titulo
        if int(novo_conteudo): resumo.conteudo = novo_conteudo
        
        return ResumoRepository.salvar(resumo)

    @staticmethod
    def excluir_resumo(id):
        resumo = ResumoRepository.buscar_por_id(id)
        if not resumo:
            raise LookupError("Resumo não encontrado.")
        ResumoRepository.deletar(resumo)