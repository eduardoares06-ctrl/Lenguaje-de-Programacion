
import tkinter as tk
from tkinter import ttk

# PALETA DE COLORES
CTE_MORADO = "#8B5CF6"
CTE_MORADO_OSCURO = "#5B3A9E"
CTE_AZUL = "#60A5FA"
CTE_ROSA = "#F472B6"
CTE_FONDO = "#F5F0FF"
CTE_BLANCO = "#FFFFFF"
CTE_TEXTO = "#49376B"

class TorresHanoi:

    def __init__(self, ventana_dat):
        self.ventana = ventana_dat
        self.ventana.title("Torres de Hanoi")
        self.ventana.geometry("850x620")
        self.ventana.configure(bg=CTE_FONDO)
        self.ventana.resizable(False, False)

        self.discos = 3
        self.varillas = [[], [], []]
        self.movimientos = []
        self.paso = 0
        self.ejecutando = False

        self.crear_interfaz()
        self.iniciar_juego()

    def crear_interfaz(self):

        titulo_dat = tk.Label(
            self.ventana,
            text="TORRES DE HANOI",
            font=("Arial", 24, "bold"),
            bg=CTE_FONDO,
            fg=CTE_MORADO_OSCURO
        )
        titulo_dat.pack(pady=15)

        subtitulo_dat = tk.Label(
            self.ventana,
            text="Resuelve el desafío paso a paso",
            font=("Arial", 11),
            bg=CTE_FONDO,
            fg=CTE_TEXTO
        )
        subtitulo_dat.pack()

        # PANEL DE CONFIGURACION
        panel_dat = tk.Frame(self.ventana, bg=CTE_FONDO)
        panel_dat.pack(pady=15)

        tk.Label(
            panel_dat,
            text="Cantidad de discos:",
            bg=CTE_FONDO,
            fg=CTE_TEXTO,
            font=("Arial", 11, "bold")
        ).pack(side="left", padx=8)

        self.selector = tk.Spinbox(
            panel_dat,
            from_=1,
            to=6,
            width=5,
            font=("Arial", 12),
            justify="center",
            command=self.iniciar_juego
        )
        self.selector.pack(side="left")

        # AREA DE DIBUJO
        self.canvas = tk.Canvas(
            self.ventana,
            width=790,
            height=330,
            bg=CTE_BLANCO,
            highlightthickness=2,
            highlightbackground="#DCCBFF"
        )
        self.canvas.pack(pady=10)

        # INFORMACION
        self.estado = tk.Label(
            self.ventana,
            text="Presiona INICIAR para comenzar",
            font=("Arial", 12, "bold"),
            bg=CTE_FONDO,
            fg=CTE_MORADO_OSCURO
        )
        self.estado.pack(pady=5)

        self.contador = tk.Label(
            self.ventana,
            text="Movimientos: 0",
            font=("Arial", 11),
            bg=CTE_FONDO,
            fg=CTE_TEXTO
        )
        self.contador.pack()

        # BOTONES
        botones_dat = tk.Frame(self.ventana, bg=CTE_FONDO)
        botones_dat.pack(pady=15)

        tk.Button(
            botones_dat,
            text="▶ INICIAR",
            bg=CTE_MORADO,
            fg=CTE_BLANCO,
            font=("Arial", 11, "bold"),
            relief="flat",
            width=13,
            command=self.iniciar
        ).pack(side="left", padx=8)

        tk.Button(
            botones_dat,
            text="↻ REINICIAR",
            bg=CTE_AZUL,
            fg=CTE_BLANCO,
            font=("Arial", 11, "bold"),
            relief="flat",
            width=13,
            command=self.iniciar_juego
        ).pack(side="left", padx=8)

        tk.Label(
            self.ventana,
            text="A: Origen       B: Auxiliar       C: Destino",
            bg=CTE_FONDO,
            fg=CTE_MORADO_OSCURO,
            font=("Arial", 10, "bold")
        ).pack(pady=5)

    # PREPARAR EL JUEGO
    def iniciar_juego(self):

        if self.ejecutando:
            self.ventana.after_cancel(self.temporizador)
            self.ejecutando = False

        self.discos = int(self.selector.get())
        self.varillas = [list(range(self.discos, 0, -1)), [], []]
        self.movimientos = []
        self.paso = 0

        self.dibujar()

        self.estado.config(text="Listo para comenzar")
        self.contador.config(text="Movimientos: 0")

    # ALGORITMO RECURSIVO
    def hanoi(self, n_dat, origen_dat, auxiliar_dat, destino_dat):

        if n_dat == 1:
            self.movimientos.append((origen_dat, destino_dat))

        else:
            self.hanoi(n_dat - 1, origen_dat, destino_dat, auxiliar_dat)

            self.movimientos.append((origen_dat, destino_dat))

            self.hanoi(n_dat - 1, auxiliar_dat, origen_dat, destino_dat)

    # INICIAR LA RESOLUCION
    def iniciar(self):

        if self.ejecutando:
            return

        self.iniciar_juego()

        self.hanoi(
            self.discos,
            0,
            1,
            2
        )

        self.ejecutando = True
        self.estado.config(text="Resolviendo las torres...")
        self.animar()

    # ANIMACION DE MOVIMIENTOS
    def animar(self):

        if self.paso < len(self.movimientos):

            origen_dat, destino_dat = self.movimientos[self.paso]

            disco_dat = self.varillas[origen_dat].pop()
            self.varillas[destino_dat].append(disco_dat)

            self.paso += 1

            self.dibujar()

            self.contador.config(
                text=f"Movimientos: {self.paso} / {len(self.movimientos)}"
            )

            self.estado.config(
                text=f"Disco {disco_dat}: {chr(65+origen_dat)} → {chr(65+destino_dat)}"
            )

            self.temporizador = self.ventana.after(
                650, self.animar
            )

        else:
            self.ejecutando = False
            self.estado.config(
                text="¡Desafío completado!"
            )

    # DIBUJAR LAS TORRES Y LOS DISCOS
    def dibujar(self):

        self.canvas.delete("all")

        posiciones_dat = [150, 395, 640]
        base_dat = 275

        colores_dat = [
            CTE_MORADO,
            CTE_AZUL,
            CTE_ROSA,
            "#A78BFA",
            "#38BDF8",
            "#F9A8D4"
        ]

        # BASE Y VARILLAS
        for i_dat, x_dat in enumerate(posiciones_dat):

            self.canvas.create_line(
                x_dat - 95, base_dat,
                x_dat + 95, base_dat,
                fill=CTE_MORADO_OSCURO,
                width=5
            )

            self.canvas.create_line(
                x_dat, 65,
                x_dat, base_dat,
                fill="#C4B5FD",
                width=7
            )

            self.canvas.create_text(
                x_dat, 300,
                text=chr(65 + i_dat),
                fill=CTE_MORADO_OSCURO,
                font=("Arial", 15, "bold")
            )

        # DIBUJAR DISCOS
        for i_dat, varilla_dat in enumerate(self.varillas):

            x_dat = posiciones_dat[i_dat]

            for nivel_dat, disco_dat in enumerate(varilla_dat):

                ancho_dat = 35 + disco_dat * 22
                y_dat = base_dat - (nivel_dat + 1) * 24

                color_dat = colores_dat[(disco_dat - 1) % len(colores_dat)]

                self.canvas.create_rectangle(
                    x_dat - ancho_dat // 2,
                    y_dat - 10,
                    x_dat + ancho_dat // 2,
                    y_dat + 10,
                    fill=color_dat,
                    outline=CTE_BLANCO,
                    width=2
                )

                self.canvas.create_text(
                    x_dat, y_dat,
                    text=str(disco_dat),
                    fill=CTE_BLANCO,
                    font=("Arial", 10, "bold")
                )


# EJECUCION DEL PROGRAMA
if __name__ == "__main__":

    ventana_dat = tk.Tk()
    aplicacion_dat = TorresHanoi(ventana_dat)
    ventana_dat.mainloop()
