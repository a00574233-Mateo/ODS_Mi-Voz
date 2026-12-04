import tkinter as tk
import os
from win_home import open_win_home
from win_form import open_win_form
from win_list import open_win_list
from win_table import open_win_table
from win_canvas import open_win_canvas


# Luis Angel Vargas Camacho
#ecargado de esta ventana

#Para windows y mac instalar pip install pyttsx3   en la terminal, 

#tambien instalar tkinker d ela libreria en caso de que no lo decte:   brew install python-tk   en la terminal

# Uso el comando 'say' de Mac para que lea el texto en voz alta. Use una  velocidad a 160 para que se entienda bien y puse el '&' al final para que no se congele la app mientras habla y aunque se este cambiando de ventanas y botones. 
def hablar(texto):
    os.system('say -r 160 "' + texto + '" &')

def main():
    root = tk.Tk()
    root.title("Mi Voz - Comunicador Visual")
    root.geometry("1280x800")
    root.configure(bg="#F7F6F2")

    # Le puse weight=1 a estas filas y columnas para que se estiren y los 4 botones principales ocupen toda la pantalla
    root.columnconfigure(0, weight=1)
    root.columnconfigure(1, weight=1)
    root.rowconfigure(1, weight=1)
    root.rowconfigure(2, weight=1)

    # En vez de cerrar el menú uso withdraw() para esconderlo y le paso 'root' a la otra ventana para poder regresar aquí después
    def ir_comida():
        hablar("Comida")
        root.withdraw()
        open_win_home(root)

    def ir_sociable():
        hablar("Saludar")
        root.withdraw()
        open_win_form(root)

    def ir_ayuda():
        hablar("Ayuda")
        root.withdraw()
        open_win_list(root)

    def ir_bano():
        hablar("Baño")
        root.withdraw()
        open_win_table(root)

    def ir_estadisticas():
        hablar("Estadísticas")
        root.withdraw()
        open_win_canvas(root)

    def salir():
        hablar("Salir")
        root.destroy()

    titulo = tk.Label(root, text="TOCA UN DIBUJO PARA HABLAR",
                      font=("Arial Rounded MT Bold", 26, "bold"),
                      bg="#ECEAE4", fg="#334E68", pady=15)
    titulo.grid(row=0, column=0, columnspan=2, sticky="ew", padx=30, pady=(20, 10))

    # Botones grandes con emojis y colores pastel distintos para ubicar cada opción mas secilla para los niños.
    # Usé highlightbackground porque en  la Mac el color normal de los botones a veces no agarra bien, y sticky="nsew" para que llenen todo su cuadro
    boton_comida = tk.Button(root, text="🍎\n\nCOMIDA",
                             font=("Arial Rounded MT Bold", 36, "bold"),
                             bg="#D1FAE5", fg="#065F46",
                             highlightbackground="#10B981", highlightthickness=5,
                             command=ir_comida)
    boton_comida.grid(row=1, column=0, sticky="nsew", padx=(30, 15), pady=15)

    boton_sociable = tk.Button(root, text="👋\n\nSALUDAR",
                               font=("Arial Rounded MT Bold", 36, "bold"),
                               bg="#DBEAFE", fg="#1E40AF",
                               highlightbackground="#3B82F6", highlightthickness=5,
                               command=ir_sociable)
    boton_sociable.grid(row=1, column=1, sticky="nsew", padx=(15, 30), pady=15)

    boton_ayuda = tk.Button(root, text="🆘\n\nAYUDA",
                            font=("Arial Rounded MT Bold", 36, "bold"),
                            bg="#FEF3C7", fg="#92400E",
                            highlightbackground="#F59E0B", highlightthickness=5,
                            command=ir_ayuda)
    boton_ayuda.grid(row=2, column=0, sticky="nsew", padx=(30, 15), pady=15)

    boton_bano = tk.Button(root, text="🚽\n\nBAÑO",
                           font=("Arial Rounded MT Bold", 36, "bold"),
                           bg="#EDE9FE", fg="#5B21B6",
                           highlightbackground="#8B5CF6", highlightthickness=5,
                           command=ir_bano)
    boton_bano.grid(row=2, column=1, sticky="nsew", padx=(15, 30), pady=15)

    # Estos dos los dejé chicos y grises a propósito para que no distraigan al niño y solo los usen los papás o maestros
    boton_stats = tk.Button(root, text=" Estadísticas para Adultos",
                            font=("Arial Rounded MT Bold", 18, "bold"),
                            bg="#E2E8F0", fg="#334155", height=2,
                            command=ir_estadisticas)
    boton_stats.grid(row=3, column=0, sticky="ew", padx=(30, 15), pady=(10, 24))

    boton_salir = tk.Button(root, text="Cerrar programa",
                            font=("Arial Rounded MT Bold", 18, "bold"),
                            bg="#E2E8F0", fg="#334155", height=2,
                            command=salir)
    boton_salir.grid(row=3, column=1, sticky="ew", padx=(15, 30), pady=(10, 24))

# se añade grid, para que los botones se acomoden en la ventana y se vean bien, y pady para que no queden pegados a los bordes de la ventana, usando row de ajuste, sticky para estirar el boton, pady  y padx para ajusta rpixeles de espacio
    root.mainloop()

if __name__ == "__main__":
    main()





#Es la primera ventana que se abre al correr el programa: el menú principal de Mi Voz. Arriba dice "Toca un dibujo para hablar" y
#abajo hay cuatro botones grandes con dibujos y colores distintos: Comida, Saludar, Ayuda y Baño. 
#Hasta abajo hay dos botones chicos y grises, uno de Estadísticas para adultos y otro para cerrar el programa, que dejamos así a propósito para que no distraigan al niño.


#Al inicio importamos la función que abre cada ventana desde su propio archivo (open_win_home, open_win_form, open_win_list, open_win_table y open_win_canvas), así el código queda separado en módulos. 
#Creamos la ventana con tk.Tk() y acomodamos los botones con grid; con weight=1 en las filas y columnas se estiran para llenar toda la pantalla.
#Cada botón dice su nombre en voz alta con hablar(), que usa el comando say de Mac con un & para que la app no se congele mientras habla. Luego esconde el menú con withdraw() y abre la ventana que le toca, pasándole root para poder regresar después. 
#Al final, root.mainloop() mantiene la app abierta.
