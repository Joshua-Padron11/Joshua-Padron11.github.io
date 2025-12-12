#importes
import tkinter as tk
from PIL import Image, ImageTk
import time
import threading

#Ventana
ventana = tk.Tk()
ventana.title("Máquina Expendedora de juegos")
ventana.geometry("900x700")

#Fondo
fondo_img = ImageTk.PhotoImage(Image.open("fondo_de_fondo.jpeg").resize((900, 700)))
tk.Label(ventana, image=fondo_img).place(x=0, y=0)

#Marco principal
maquina = tk.Frame(ventana, bg="#1c6547", bd=8, relief="ridge")
maquina.place(x=150, y=20, width=650, height=660)

#Variables
dinero = tk.IntVar(value=0)
cambio = tk.IntVar(value=0)

#Etiquetas
(Image.open("maquina.png").resize((90, 120)))
tk.Label(maquina, text="                     MÁQUINA EXPENDEDORA                  ", font=("Arial", 18, "bold"), bg="#46693e").place(x=130, y=10)
tk.Label(maquina, text="Dinero ingresado:", font=("Arial", 14, "bold"), bg="#146654").place(x=40, y=60)
lbl_dinero = tk.Label(maquina, textvariable=dinero, font=("Arial", 14, "bold"), bg="white", fg="black", width=8, relief="solid", bd=2)
lbl_dinero.place(x=220, y=60)
lbl_cambio = tk.Label(maquina, text="Cambio: $0", font=("Arial", 13, "bold"), bg="#75c049", relief="solid", bd=2)
lbl_cambio.place(x=40, y=100)
mensaje = tk.Label(maquina, text="", font=("Arial", 12, "bold"), bg="#1c1c1c", fg="red", relief="solid", bd=2)
mensaje.place(x=40, y=140)

#Botones de dinero
tk.Button(maquina, text="$10", width=6, font=("Arial", 12, "bold"), command=lambda: [dinero.set(dinero.get()+10), mensaje.config(text="")]).place(x=20, y=180)
tk.Button(maquina, text="$20", width=6, font=("Arial", 12, "bold"), command=lambda: [dinero.set(dinero.get()+20), mensaje.config(text="")]).place(x=100, y=180)
tk.Button(maquina, text="$50", width=6, font=("Arial", 12, "bold"), command=lambda: [dinero.set(dinero.get()+50), mensaje.config(text="")]).place(x=180, y=180)
tk.Button(maquina, text="$100", width=6, font=("Arial", 12, "bold"), command=lambda: [dinero.set(dinero.get()+100), mensaje.config(text="")]).place(x=260, y=180)

#Carga imágenes
juego1_imgJoshuaRafael = ImageTk.PhotoImage(Image.open("juego1.png").resize((90, 120)))
juego2_imgJoshuaRafael = ImageTk.PhotoImage(Image.open("juego2.png").resize((90, 120)))
juego3_imgJoshuaRafael = ImageTk.PhotoImage(Image.open("juego3.png").resize((90, 120)))
juego4_imgJoshuaRafael = ImageTk.PhotoImage(Image.open("juego4.png").resize((90, 120)))
juego5_imgJoshuaRafael = ImageTk.PhotoImage(Image.open("juego5.png").resize((90, 120)))
juego6_imgJoshuaRafael = ImageTk.PhotoImage(Image.open("juego6.png").resize((90, 120)))
juego7_imgJoshuaRafael = ImageTk.PhotoImage(Image.open("juego7.png").resize((90, 120)))
juego8_imgJoshuaRafael = ImageTk.PhotoImage(Image.open("juego8.png").resize((90, 120)))


#Productos (alineados)

productos_info = [
    (juego1_imgJoshuaRafael, 60, 420),
    (juego2_imgJoshuaRafael, 60, 520),
    (juego3_imgJoshuaRafael, 200, 420),
    (juego4_imgJoshuaRafael, 200, 520),
    (juego5_imgJoshuaRafael, 340, 420),
    (juego6_imgJoshuaRafael, 340, 520),
    (juego7_imgJoshuaRafael, 480, 420),
    (juego8_imgJoshuaRafael, 480, 520),
]

for img, y, x in productos_info:
    tk.Label(maquina, image=img, bg="#050907").place(x=x, y=y)



#Precios
precio_juego1 = 18
precio_juego2 = 15
precio_juego3 = 20
precio_juego4 = 30
precio_juego5 = 40
precio_juego6 = 50
precio_juego7 = 60
precio_juego8 = 80

#Salida
salida = tk.Label(maquina, bg="white", relief="sunken")
salida.place(x=150, y=450)

#Animación (mejorada)
def animar_producto():
    def animacion():
        # Subida rápida
        for i in range(10):
            salida.place(x=150, y=450 - i * 8)
            ventana.update()
            time.sleep(0.02)

        # Bajada con rebote suave
        for i in range(12):
            rebote = int((i ** 1.4))  # curva de aceleración
            salida.place(x=150, y=370 + rebote)
            ventana.update()
            time.sleep(0.03)

        salida.place(x=150, y=450)  # posición final

    threading.Thread(target=animacion).start()



#Función comprar
comprar = lambda precio, imagen: (
    [dinero.set(dinero.get() - precio),
     salida.config(image=imagen),
     animar_producto(),
     mensaje.config(text="Producto dispensado", fg="green"),
     lbl_dinero.config(fg="black")]
    if dinero.get() >= precio
    else mensaje.config(text="Dinero insuficiente", fg="red")
)

#Botones de productos (alineados verticalmente en el lado izquierdo)
botones_info = [
    ("Hollow King $18", precio_juego1, juego1_imgJoshuaRafael),
    ("Undertale $15", precio_juego2, juego2_imgJoshuaRafael),
    ("Cuphead $20", precio_juego3, juego3_imgJoshuaRafael),
    ("Balatro $30", precio_juego4, juego4_imgJoshuaRafael),
    ("Celeste $40", precio_juego5, juego5_imgJoshuaRafael),
    ("Spiritfarer $40", precio_juego6, juego6_imgJoshuaRafael),
    ("Slay the Spire $60", precio_juego7, juego7_imgJoshuaRafael),
    ("Firewatch $80", precio_juego8, juego8_imgJoshuaRafael),
]

for i, (texto, precio, img) in enumerate(botones_info):
    y_pos = 259 + i * 45
    tk.Button(maquina, text=texto, bg="#75c049", fg="black", font=("Arial", 11, "bold"),
              command=lambda p=precio, im=img: comprar(p, im)).place(x=3, y=y_pos)

#Botón de cambio
tk.Button(maquina, text="Devolver cambio", bg="#46693e", fg="black", font=("Arial", 12, "bold"),
          command=lambda: [
              cambio.set(dinero.get()),
              lbl_cambio.config(text=f"Cambio: ${cambio.get()}"),
              dinero.set(0),
              mensaje.config(text="Cambio devuelto", fg="green")
          ]).place(x=120, y=580)

#Botón tomar producto
tk.Button(maquina, text="Tomar producto", bg="#46693e", fg="black", font=("Arial", 12, "bold"),
          command=lambda: [salida.config(image="", text="Producto tomado"), setattr(salida, 'image', )]).place(x=270, y=580)

ventana.mainloop()
