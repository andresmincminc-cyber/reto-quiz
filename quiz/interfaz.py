import tkinter as tk
from tkinter import ttk

from quiz.almacenamiento import ErrorAlmacenamiento, cargar_historial, guardar_partida, mejores_cinco
from quiz.modelo import Partida
from quiz.preguntas import BANCO_PREGUNTAS


class Aplicacion:
    def __init__(self, ventana):
        self.ventana = ventana
        ventana.title("Colombia al dedillo")
        ventana.minsize(610, 520)
        for color, alto in [("#f3c62e", 8), ("#204d92", 4), ("#ba3140", 4)]:
            tk.Frame(ventana, bg=color, height=alto).pack(fill="x")
        self.panel = ttk.Frame(ventana, padding=24)
        self.panel.pack(fill="both", expand=True)
        self.alias = tk.StringVar()
        self.aviso = tk.StringVar()
        self.indice = tk.IntVar(value=-1)
        self.inicio()

    def pantalla(self, titulo):
        for widget in self.panel.winfo_children():
            widget.destroy()
        self.aviso.set("")
        ttk.Label(self.panel, text=titulo, font=("Segoe UI", 22, "bold")).pack(anchor="w", pady=(0, 12))

    def texto(self, texto):
        ttk.Label(self.panel, text=texto, wraplength=550, justify="left",
                  font=("Segoe UI", 12)).pack(anchor="w", pady=4)

    def boton(self, texto, accion):
        boton = ttk.Button(self.panel, text=texto, command=accion)
        boton.pack(anchor="w", pady=5, ipadx=8, ipady=3)
        boton.bind("<Return>", lambda e: (boton.invoke(), "break")[1])
        return boton

    def mensaje(self):
        ttk.Label(self.panel, textvariable=self.aviso, wraplength=540,
                  foreground="#76351c").pack(anchor="w", pady=4)

    def inicio(self):
        self.pantalla("Colombia al dedillo")
        self.texto("Diez preguntas de cultura colombiana. Cada acierto vale 10 puntos.")
        self.texto("Alias (2 a 20 caracteres)")
        entrada = ttk.Entry(self.panel, textvariable=self.alias, width=30)
        entrada.pack(anchor="w")
        entrada.bind("<Return>", lambda e: self.iniciar())
        self.boton("Iniciar partida", self.iniciar)
        self.mensaje()
        self.clasificacion()
        entrada.focus_set()

    def iniciar(self):
        try:
            self.partida = Partida(self.alias.get(), BANCO_PREGUNTAS)
        except ValueError as exc:
            self.aviso.set(str(exc))
            return
        self.alias.set(self.partida.alias)
        self.registro = None
        self.pregunta()

    def pregunta(self):
        p = self.partida
        self.pantalla(f"Pregunta {p.numero_actual} de {p.total}")
        self.texto(p.pregunta_actual.enunciado)
        self.indice.set(-1)
        self.opciones = []
        for i, opcion in enumerate(p.pregunta_actual.opciones):
            radio = ttk.Radiobutton(self.panel, text=f"{'ABCD'[i]}. {opcion}",
                                    variable=self.indice, value=i, takefocus=True)
            radio.pack(anchor="w", pady=5)
            radio.bind("<Return>", lambda e: (e.widget.invoke(), "break")[1])
            self.opciones.append(radio)
        self.confirmar_btn = self.boton("Confirmar respuesta", self.confirmar)
        self.mensaje()
        self.opciones[0].focus_set()

    def confirmar(self):
        if self.confirmar_btn.instate(["disabled"]):
            return
        pregunta = self.partida.pregunta_actual
        try:
            correcta = self.partida.responder(self.indice.get())
        except ValueError as exc:
            self.aviso.set(str(exc))
            return
        for widget in [*self.opciones, self.confirmar_btn]:
            widget.state(["disabled"])
        respuesta = pregunta.opciones[pregunta.indice_correcto]
        mensaje = "¡Correcto! +10 puntos." if correcta else f"Incorrecto. La respuesta era {respuesta}."
        self.aviso.set(mensaje)
        if self.partida.numero_actual == self.partida.total:
            if not self.partida.terminada:
                self.partida.siguiente()
            try:
                self.registro = guardar_partida(self.partida)
            except ErrorAlmacenamiento as exc:
                self.aviso.set(f"{mensaje} {exc}")
            self.boton("Ver resultado", self.resultado).focus_set()
        else:
            self.boton("Siguiente pregunta", self.siguiente).focus_set()

    def siguiente(self):
        self.partida.siguiente()
        self.pregunta()

    def resultado(self):
        p = self.partida
        self.pantalla("Resultado de la partida")
        self.texto(f"{p.alias}  ·  {p.puntaje}/100 puntos")
        self.texto(f"{p.aciertos} aciertos   ·   {p.errores} errores")
        try:
            if self.registro is None:
                self.registro = guardar_partida(p)
            self.texto(f"Partida {self.registro['numero']} guardada.")
        except ErrorAlmacenamiento as exc:
            self.texto(str(exc))
            self.boton("Reintentar guardado", self.resultado)
        self.clasificacion()
        self.boton("Volver a jugar", self.inicio).focus_set()

    def clasificacion(self):
        self.texto("Las cinco mejores partidas")
        try:
            filas = mejores_cinco(cargar_historial())
        except (ErrorAlmacenamiento, ValueError) as exc:
            self.texto(str(exc))
            return
        if not filas:
            self.texto("Aún no hay partidas terminadas.")
        for puesto, fila in enumerate(filas, 1):
            self.texto(f"{puesto}.  {fila['alias']}   ·   {fila['puntaje']} puntos   ·   partida {fila['numero']}")

