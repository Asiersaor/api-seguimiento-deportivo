from pydantic import BaseModel, Field, EmailStr

class UsuarioBase(BaseModel):
    usuario: str = Field(min_length=1, max_length=80)
    email: EmailStr

class UsuarioRegistro(UsuarioBase):
    password: str = Field(min_length=8, max_length=128)

class UsuarioInicioSesion(BaseModel):
    usuario_o_email: str = Field(min_length=1, max_length=254)
    password: str = Field(min_length=8, max_length=128)

class UsuarioSalida(UsuarioBase):
    id: int

class TokenSalida(BaseModel):
    access_token: str
    token_type: str = "bearer"

class UsuarioActualizacion(UsuarioBase):
    pass

class UsuarioCambioContraseña(BaseModel):
    password_actual: str = Field(min_length=8, max_length=128)
    password_nueva: str = Field(min_length=8, max_length=128)