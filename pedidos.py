def registrar_pedido(cliente, producto, cantidad):
    pedido = {
        "cliente": cliente,
        "producto": producto,
        "cantidad": cantidad,
        "estado": "Pendiente"
    }
    return pedido

pedido = registrar_pedido("Juan", "Notebook", 1)
print(pedido)
