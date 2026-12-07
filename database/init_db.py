import bcrypt

from database.connection import (
    Base,
    engine,
    SessionLocal
)

from database.models import (
    Usuario
)

# cria tabelas

Base.metadata.create_all(
    bind=engine
)

# cria usuário admin

db = SessionLocal()

usuario_admin = db.query(
    Usuario
).filter(
    Usuario.usuario == "admin"
).first()

if not usuario_admin:

    senha_hash = bcrypt.hashpw(
        "admin123".encode(),
        bcrypt.gensalt()
    ).decode()

    novo_usuario = Usuario(
        nome="Administrador",
        usuario="admin",
        senha=senha_hash,
        perfil="Administrador"
    )

    db.add(novo_usuario)

    db.commit()

db.close()

print("Banco criado com sucesso")
