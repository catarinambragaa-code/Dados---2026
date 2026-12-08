usuarios = {
    "usuario_01":{
        "nome":"Carlos",
        "contato":{"email":"carlos@gmail.com","cidade":"Petrópolis"},
        "notas":[9.5, 10.0, 9.0],
    },
    "usuario_02":{
        "nome":"Adriana",
        "contato":{"email":"adriana@gmail.com","cidade":"Rio de Janeiro"},
        "notas":[5.5, 8.0, 9.0],
    }
}

print(usuarios["usuario_02"]["contato"]["email"])