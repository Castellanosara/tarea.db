from tkinter import *
import sqlite3

# ================= CONEXIÓN A TU BASE =================
conexion = sqlite3.connect("tarea.db")
cursor = conexion.cursor()

# ================= VENTANA =================
ventana = Tk()
ventana.title("Lista de Tareas")
ventana.geometry("400x500")

Label(ventana, text="Nueva tarea").pack(pady=5)

entrada_tarea = Entry(ventana, width=30)
entrada_tarea.pack()

frame_tareas = Frame(ventana)
frame_tareas.pack(pady=10)

# ================= FUNCIONES =================

def mostrar_tareas():
    for widget in frame_tareas.winfo_children():
        widget.destroy()

    cursor.execute("SELECT * FROM tareas")
    filas = cursor.fetchall()

    for fila in filas:
        id_tarea = fila[0]
        descripcion = fila[1]
        estado = fila[2]

        var = IntVar(value=estado)

        chk = Checkbutton(
            frame_tareas,
            text=descripcion,
            variable=var,
            command=lambda i=id_tarea, v=var: cambiar_estado(i, v)
        )
        chk.pack(anchor="w")

        if estado == 1:
            chk.select()


def agregar_tarea():
    tarea = entrada_tarea.get()
    if tarea != "":
        cursor.execute(
            "INSERT INTO tareas (descripcion, estado) VALUES (?, 0)",
            (tarea,)
        )
        conexion.commit()
        entrada_tarea.delete(0, END)
        mostrar_tareas()


def cambiar_estado(id_tarea, var):
    nuevo_estado = var.get()
    cursor.execute(
        "UPDATE tareas SET estado=? WHERE id=?",
        (nuevo_estado, id_tarea)
    )
    conexion.commit()

# ================= BOTONES =================
Button(ventana, text="Agregar Tarea", command=agregar_tarea).pack(pady=5)
Button(ventana, text="Actualizar Lista", command=mostrar_tareas).pack(pady=5)

mostrar_tareas()

ventana.mainloop()