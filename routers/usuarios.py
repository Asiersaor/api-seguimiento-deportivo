from fastapi import APIRouter, HTTPException
from psycopg.errors import UniqueViolation
from schemas.usuario import UsuarioSalida, UsuarioRegistro, UsuarioActualizacion, UsuarioCambioContraseña
from database import conexion
from services.seguridad import hashear_password, verificar_password

router = APIRouter(prefix="/usuarios", tags=["Usuarios y registro"])

consulta_crear_usuario = "INSERT INTO usuarios (usuario, email, password_hash) VALUES (%s, %s, %s) RETURNING id;"
consulta_ver_usuarios = "SELECT id, usuario, email FROM usuarios;"
consulta_ver_usuario_especifico = "SELECT id, usuario, email FROM usuarios WHERE id = %s;"
consulta_modificacion_usuario = "UPDATE usuarios SET usuario = %s, email = %s WHERE id = %s;"
consulta_modificacion_contraseña = "UPDATE usuarios SET password_hash = %s WHERE id = %s;"
consulta_eliminar_usuario = "DELETE FROM usuarios WHERE id = %s;"
consulta_ver_usuario_con_password = "SELECT id, usuario, email, password_hash FROM usuarios WHERE id = %s;"

@router.post("",response_model=UsuarioSalida)
def añadir_usuario(usuario: UsuarioRegistro):
    con, cur = conexion.conexion_sql()
    try:
        email = str(usuario.email).lower()
        password_hash = hashear_password(usuario.password)
        try:
            cur.execute(consulta_crear_usuario, (usuario.usuario, email, password_hash))   
        except UniqueViolation:
            raise HTTPException(status_code=409, detail="Ya existe un usuario con ese email o nombre de usuario.")      
        usuario_id = cur.fetchone()["id"]
        usuario_salida = UsuarioSalida(usuario=usuario.usuario, email=email, id=usuario_id)
        con.commit()
    finally:
        con.close()
    return usuario_salida

@router.get("",response_model=list[UsuarioSalida])
def consultar_usuarios():
    con, cur = conexion.conexion_sql()
    try:
        cur.execute(consulta_ver_usuarios)
        usuarios = cur.fetchall()
        lista_usuarios = [dict(usuario)for usuario in usuarios]
    finally:
        con.close()
    return lista_usuarios

@router.get("/{usuario_id}",response_model=UsuarioSalida)
def consultar_usuario_especifico(usuario_id: int):
    con, cur = conexion.conexion_sql()
    try:
        cur.execute(consulta_ver_usuario_especifico,(usuario_id, ))
        usuario = cur.fetchone()
        if usuario is None:
            raise HTTPException(status_code=404, detail="Este usuario no existe.")
        usuario_dict = dict(usuario)
    finally:
        con.close()
    return usuario_dict

@router.delete("/{usuario_id}", status_code=204)
def eliminar_usuario(usuario_id: int):
    con, cur = conexion.conexion_sql()
    try:
        cur.execute(consulta_eliminar_usuario,(usuario_id,))
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail= "Este usuario no existe.")
        con.commit()
    finally:
        con.close()

@router.put("/{usuario_id}",response_model=UsuarioSalida)
def modificar_usuario(usuario: UsuarioActualizacion, usuario_id: int):
    con, cur = conexion.conexion_sql()
    try:
        email = str(usuario.email).lower()
        try:
            cur.execute(consulta_modificacion_usuario, (usuario.usuario, email, usuario_id))
            if cur.rowcount == 0:
                raise HTTPException(status_code=404, detail= "Este usuario no existe.")
        except UniqueViolation:
            raise HTTPException(status_code=409, detail="Ya existe un usuario con ese email o nombre de usuario.")      
        usuario_salida = UsuarioSalida(usuario=usuario.usuario, email=email, id=usuario_id)
        con.commit()
    finally:
        con.close()
    return usuario_salida

@router.put("/{usuario_id}/password",response_model=UsuarioSalida)
def modificar_contraseña(datos: UsuarioCambioContraseña, usuario_id: int):
    con, cur = conexion.conexion_sql()
    try:
        cur.execute(consulta_ver_usuario_con_password , (usuario_id,))
        usuario = cur.fetchone()
        if usuario is None:
            raise HTTPException(status_code=404, detail= "Este usuario no existe.")
        if not verificar_password(datos.password_actual, usuario["password_hash"]):
            raise HTTPException(status_code=401, detail="La contraseñas actual no es correcta.") 
        nuevo_hash = hashear_password(datos.password_nueva)
        cur.execute(consulta_modificacion_contraseña,(nuevo_hash, usuario_id))
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail= "Este usuario no existe.")     
        usuario_salida = UsuarioSalida(id=usuario["id"], usuario=usuario["usuario"], email=usuario["email"])
        con.commit()
    finally:
        con.close()
    return usuario_salida