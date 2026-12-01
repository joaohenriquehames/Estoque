from typing import Annotated
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from usuarios.usuario import Usuario
from usuarios import repositorio as repo_usuarios

# Define o esquema de autenticação Bearer (gera o botão "Authorize" no /docss)
esquema_token = HTTPBearer()

def obter_usuario_atual(
    credenciais: Annotated[HTTPAuthorizationCredentials, Depends(esquema_token)]
) -> Usuario:
    token = credenciais.credentials
    usuario = repo_usuarios.buscar_por_token(token)
    
    if not usuario:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido ou expirado."
        )
        
    return usuario

# Tipo reutilizado nas rotas (ex: def listar(quem: UsuarioAtual):)
UsuarioAtual = Annotated[Usuario, Depends(obter_usuario_atual)]