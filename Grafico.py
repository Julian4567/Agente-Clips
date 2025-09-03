import tkinter as tk
from tkinter import messagebox


def mostrar_recomendacion():
    vehiculo = opcion.get()
    if vehiculo == "auto":
        recomendacion = "🚗 Parquear su auto en el espacio naranja."
    elif vehiculo == "moto":
        recomendacion = "🏍️ Parquear su moto en el espacio verde."
    elif vehiculo == "bicicleta":
        recomendacion = "🚲 Parquear su bicicleta en el espacio azul."
    elif vehiculo == "cuatrimoto":
        recomendacion = "🛻 Parquear su cuatrimoto en el espacio café."
    elif vehiculo == "bus":
        recomendacion = "🚌 Parquear su bus en el espacio gris."
    else:
        recomendacion = "Seleccione un tipo de vehículo."
    messagebox.showinfo("Recomendación", recomendacion)

# Ventana principal
ventana = tk.Tk()
ventana.title("🚦 Sistema de Estacionamiento Inteligente")
ventana.geometry("500x400")
ventana.configure(bg="#38871D")  # Fondo gris claro

# Frame central
frame = tk.Frame(ventana, bg="white", bd=2, relief="groove")
frame.place(relx=0.5, rely=0.5, anchor="center", width=400, height=300)

# Título
titulo = tk.Label(frame, text="Seleccione su tipo de vehículo", 
                  font=("Helvetica", 16, "bold"), bg="white", fg="#333")
titulo.pack(pady=15)

# Opciones de vehículos
opcion = tk.StringVar()
opcion.set("auto")  # Valor por defecto

tipos = [("🚗 Auto", "auto"),
         ("🏍️ Moto", "moto"),
         ("🚲 Bicicleta", "bicicleta"),
         ("🏎️ Cuatrimoto", "cuatrimoto"),
         ("🚌 Bus", "bus")]

for texto, valor in tipos:
    tk.Radiobutton(frame, text=texto, variable=opcion, value=valor, 
                   font=("Helvetica", 12), bg="white", fg="#444",
                   activebackground="white", selectcolor="#e0e0e0").pack(anchor="w", padx=50)

# Botón con estilo
def on_enter(e):
    boton.config(bg="#4CAF50", fg="white")
def on_leave(e):
    boton.config(bg="#e0e0e0", fg="black")

boton = tk.Button(frame, text="Mostrar recomendación", command=mostrar_recomendacion,
                  font=("Helvetica", 12, "bold"), bg="#e0e0e0", fg="black",
                  relief="flat", padx=10, pady=5)
boton.pack(pady=20)

boton.bind("<Enter>", on_enter)
boton.bind("<Leave>", on_leave)

ventana.mainloop()
