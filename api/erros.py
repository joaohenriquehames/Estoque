from fastapi import HTTPException, status

def proibido(mensagem: str = "Acesso negado.") -> HTTPException:
    return HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail=mensagem
    )

def nao_encontrado(mensagem: str = "Recurso não encontrado.") -> HTTPException:
    return HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=mensagem
    )

def recusado(mensagem: str = "Operação recusada.") -> HTTPException:
    return HTTPException(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        detail=mensagem
    )
