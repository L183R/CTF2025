USERS = {
    "Sofia.is.Punk": {
        "password": "t1eRr4/Pl4nA",
        "flag": "la-bandera-es{hellfire}",
    },
    "Flatfunkel": {
        "password": "V3rd4d/0cult4",
        "flag": "la-bandera-es{rednex}",
    },
    "Despertaerum": {
        "password": "305_278pragA",
        "flag": "lla-bandera-es{mulder}",
    },
    "M3phistos": {
        "password": "OPR-33",
        "flag": "lla-bandera-es{prim}",
    },
}

def obtener_bandera(usuario: str, contrasena: str) -> str | None:
    """Devuelve la bandera asociada al usuario si las credenciales son válidas."""
    datos = USERS.get(usuario)
    if datos and contrasena == datos["password"]:
        return datos["flag"]
    return None


def main() -> None:
    usuario = input("Usuario: ")
    contrasena = input("Contraseña: ")
    bandera = obtener_bandera(usuario, contrasena)
    if bandera:
        print(bandera)
    else:
        print("Usuario o contraseña incorrectos")


if __name__ == "__main__":
    main()