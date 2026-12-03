from typing import Annotated
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from usuarios.usuario import Usuario
from usuarios import repositorio as repo_usuarios

esquema_token = HTTPBearer()

def obter_usuario_atual(
    credenciais: Annotated[HTTPAuthorizationCredentials, Depends(esquema_token)]
) -> Usuario:
    token = credenciais.credentials
    usuario = repo_usuarios.buscar_por_token(token)
    
    if not usuario:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Entre no sistema primeiro."
        )
        
    return usuario

UsuarioAtual = Annotated[Usuario, Depends(obter_usuario_atual)]
