"""Interfaz de escritorio del atlas de curiosidades de Colombia."""
from pathlib import Path
import tkinter as tk
from tkinter import ttk
import webbrowser

from quiz.almacenamiento import (
    ErrorAlmacenamiento, cargar_historial, guardar_partida, mejores_cinco,
)
from quiz.modelo import Partida
from quiz.preguntas import BANCO_PREGUNTAS, POSTALES


PAPEL = "#f6f3e9"
TINTA = "#123831"
VERDE = "#155747"
MUTED = "#496259"
BLANCO = "#fffdf6"
ORO = "#f2bd43"
BORDE = "#d3d8ca"
ACIERTO = "#d8ebcd"
ERROR = "#f8ded0"
IMAGENES = Path(__file__).with_name("postales")


def rotulo(parent, texto, size=11, color=TINTA, fondo=PAPEL, familia="Segoe UI",
           peso="normal", **kwargs):
    return tk.Label(parent, text=texto, font=(familia, size, peso), fg=color,
                    bg=fondo, justify="left", anchor="w", **kwargs)


def boton(parent, texto, accion, fondo=VERDE, color=BLANCO, **kwargs):
    widget = tk.Button(parent, text=texto, command=accion, font=("Segoe UI", 11, "bold"),
                       bg=fondo, fg=color, activebackground=ORO, activeforeground=TINTA,
                       relief="flat", bd=0, padx=16, pady=8, cursor="hand2",
                       highlightthickness=1, highlightbackground=BORDE,
                       highlightcolor="#ae7411", **kwargs)
    widget.bind("<Return>", lambda event: (widget.invoke(), "break")[1])
    return widget


class Aplicacion:
    def __init__(self, ventana):
        self.root = ventana
        self.root.title("Colombia al dedillo | Atlas de curiosidades")
        ancho = min(1080, ventana.winfo_screenwidth() - 50)
        alto = min(760, ventana.winfo_screenheight() - 85)
        ventana.geometry(f"{ancho}x{alto}")
        ventana.minsize(min(700, ancho), min(480, alto))
        ventana.configure(bg=PAPEL)
        self.alias = tk.StringVar()
        self.modo = ""
        self.partida = None
        self.fotos = {}
        self.cabecera = tk.Frame(ventana, bg=TINTA, padx=22, pady=9)
        self.cabecera.pack(fill="x")
        rotulo(self.cabecera, "CO   /   Colombia al dedillo", 13, BLANCO, TINTA,
               peso="bold").pack(side="left")
        self.estado = rotulo(self.cabecera, "", 10, ORO, TINTA, familia="Consolas")
        self.estado.pack(side="right")
        franja = tk.Frame(ventana, height=3)
        franja.pack(fill="x")
        for i, (color, proporcion) in enumerate(((ORO, 2), ("#2768a2", 1), ("#d45545", 1))):
            franja.columnconfigure(i, weight=proporcion)
            tk.Frame(franja, bg=color, height=3).grid(row=0, column=i, sticky="ew")
        self.lienzo = tk.Canvas(ventana, bg=PAPEL, highlightthickness=0)
        self.scroll = ttk.Scrollbar(ventana, orient="vertical", command=self.lienzo.yview)
        self.scroll.pack(side="right", fill="y")
        self.lienzo.pack(side="left", fill="both", expand=True)
        self.lienzo.configure(yscrollcommand=self.scroll.set)
        self.pagina = tk.Frame(self.lienzo, bg=PAPEL)
        self.marco = self.lienzo.create_window(0, 0, window=self.pagina, anchor="nw")
        self.pagina.bind("<Configure>", lambda e: self.lienzo.configure(
            scrollregion=self.lienzo.bbox("all")))
        self.lienzo.bind("<Configure>", lambda e: self.lienzo.itemconfigure(
            self.marco, width=e.width))
        ventana.bind("<MouseWheel>", self.rueda)
        ventana.bind("<KeyPress>", self.atajo)
        ventana.bind("<FocusIn>", self.mostrar_foco, add="+")
        self.inicio()

    def rueda(self, event):
        if self.pagina.winfo_height() > self.lienzo.winfo_height():
            self.lienzo.yview_scroll(-int(event.delta / 120), "units")

    def mostrar_foco(self, event):
        w = event.widget
        if not isinstance(w, (tk.Button, tk.Entry)) or w.winfo_toplevel() != self.root:
            return
        y = w.winfo_rooty() - self.pagina.winfo_rooty()
        top = self.lienzo.canvasy(0)
        alto = self.lienzo.winfo_height()
        if y < top or y + w.winfo_height() > top + alto:
            self.lienzo.yview_moveto(max(0, y - alto // 2) / max(1, self.pagina.winfo_height()))

    def pantalla(self, modo, marcador):
        self.modo = modo
        self.estado.config(text=marcador)
        for w in self.pagina.winfo_children():
            w.destroy()
        self.lienzo.yview_moveto(0)
        cuerpo = tk.Frame(self.pagina, bg=PAPEL, padx=24, pady=22)
        cuerpo.pack(fill="x")
        cuerpo.columnconfigure(0, weight=1)
        self.izq = tk.Frame(cuerpo, bg=PAPEL)
        self.izq.grid(row=0, column=0, sticky="new", padx=(0, 20))
        self.der = tk.Frame(cuerpo, bg=TINTA)
        self.der.grid(row=0, column=1, sticky="ne")

    def cartel(self, archivo, lugar, titulo):
        clave = (archivo, self.root.winfo_width() < 900 and self.root.winfo_width() > 1
                 or self.root.winfo_screenwidth() < 940)
        if clave not in self.fotos:
            foto = tk.PhotoImage(file=str(IMAGENES / (archivo + ".png")))
            self.fotos[clave] = foto.subsample(2) if clave[1] else foto
        tk.Label(self.der, image=self.fotos[clave], bd=0, bg=TINTA).pack()
        rotulo(self.der, lugar.upper(), 9, ORO, TINTA, familia="Consolas",
               wraplength=165 if clave[1] else 305).pack(fill="x", padx=10, pady=(9, 1))
        rotulo(self.der, titulo, 13, BLANCO, TINTA, familia="Georgia",
               wraplength=165 if clave[1] else 305).pack(fill="x", padx=10, pady=(0, 10))

    def titulo(self, texto, tam=23):
        label = rotulo(self.izq, texto, tam, familia="Georgia", peso="bold", wraplength=420)
        label.pack(fill="x", pady=(7, 10))
        self.izq.bind("<Configure>", lambda e: label.config(wraplength=max(180, e.width - 6)),
                      add="+")

    def inicio(self):
        self.pantalla("inicio", "ATLAS ILUSTRADO")
        self.cartel("cocora", "Valle de Cocora · Quindío", "Palmas entre nubes")
        rotulo(self.izq, "CUADERNO DE CAMPO", 10, VERDE, familia="Consolas").pack(anchor="w")
        self.titulo("Colombia\nal dedillo.", 39)
        rotulo(self.izq, "Diez postales esconden diez historias. ¿Cuántas reconocerías antes de darles la vuelta?",
               13, MUTED, wraplength=335).pack(anchor="w", pady=(0, 16))
        rotulo(self.izq, "Tu alias", peso="bold").pack(anchor="w")
        self.entrada = tk.Entry(self.izq, textvariable=self.alias, font=("Segoe UI", 14),
                                relief="solid", bd=1, width=20, bg=BLANCO, fg=TINTA)
        self.entrada.pack(anchor="w", ipady=5, pady=4)
        self.aviso = rotulo(self.izq, "Entre 2 y 20 caracteres", 10, MUTED)
        self.aviso.pack(anchor="w")
        boton(self.izq, "Empezar recorrido  →", self.empezar).pack(anchor="w", pady=(12, 6))
        boton(self.izq, "Ver los cinco mejores", self.ranking, PAPEL, VERDE).pack(anchor="w")
        self.entrada.bind("<Return>", lambda e: (self.empezar(), "break")[1])
        self.entrada.focus_set()

    def empezar(self):
        try:
            self.partida = Partida(self.alias.get(), BANCO_PREGUNTAS)
        except ValueError as exc:
            self.aviso.config(text=str(exc), fg="#973821", wraplength=280)
            self.entrada.focus_set()
            return
        self.guardada = False
        self.recorrido()

    def recorrido(self):
        p = self.partida
        pregunta = p.pregunta_actual
        ficha = POSTALES[pregunta.id]
        self.elegida = None
        self.confirmada = False
        self.pantalla("juego", f"{p.alias}   /   {p.puntaje:03d} PTS")
        self.cartel(ficha.imagen, ficha.lugar, ficha.titulo)
        rotulo(self.izq, f"POSTAL {p.numero_actual:02d} / {p.total:02d}    ·    {ficha.tema.upper()}",
               10, VERDE, familia="Consolas").pack(anchor="w")
        progreso = tk.Frame(self.izq, bg=PAPEL)
        progreso.pack(fill="x", pady=(9, 4))
        for i in range(p.total):
            progreso.columnconfigure(i, weight=1, uniform="tramo")
            color = VERDE if i + 1 < p.numero_actual else ORO if i + 1 == p.numero_actual else BORDE
            tk.Frame(progreso, height=4, bg=color).grid(row=0, column=i, padx=(0, 3), sticky="ew")
        self.titulo(pregunta.enunciado, 20)
        self.opciones = []
        for i, texto in enumerate(pregunta.opciones):
            b = boton(self.izq, f"{'ABCD'[i]}    {texto}", lambda n=i: self.elegir(n),
                      BLANCO, TINTA, anchor="w", justify="left", wraplength=360)
            b.pack(fill="x", pady=2)
            b.bind("<Enter>", lambda e, n=i: self.resaltar(n, True))
            b.bind("<Leave>", lambda e, n=i: self.resaltar(n, False))
            self.opciones.append(b)
        self.izq.bind("<Configure>", lambda e: [b.config(wraplength=max(155, e.width-44))
                                                for b in self.opciones], add="+")
        self.accion = boton(self.izq, "Confirmar respuesta", self.confirmar)
        self.accion.pack(anchor="w", pady=(12, 4))
        self.mensaje = rotulo(self.izq, "Elige con un clic, con A–D o con 1–4.", 10, MUTED)
        self.mensaje.pack(anchor="w")
        self.root.focus_set()

    def resaltar(self, indice, dentro):
        if not self.confirmada and indice != self.elegida:
            self.opciones[indice].config(bg="#e6ebdd" if dentro else BLANCO)

    def atajo(self, event):
        if self.modo != "juego" or event.widget.winfo_toplevel() != self.root:
            return
        tecla = event.keysym.lower()
        if tecla in list("abcd1234") and not self.confirmada:
            self.elegir("abcd".index(tecla) if tecla in "abcd" else "1234".index(tecla))
            return "break"
        if tecla == "return" and not isinstance(event.widget, tk.Button):
            self.accion.invoke()
            return "break"

    def elegir(self, indice):
        if self.confirmada:
            return
        self.elegida = indice
        for i, b in enumerate(self.opciones):
            b.config(bg=TINTA if i == indice else BLANCO, fg=BLANCO if i == indice else TINTA)
        self.mensaje.config(text="Puedes cambiar tu elección antes de confirmar.", fg=MUTED)
        self.accion.focus_set()

    def confirmar(self):
        if self.confirmada:
            return
        if self.elegida is None:
            self.mensaje.config(text="Primero elige una de las cuatro respuestas.", fg="#973821")
            return
        p = self.partida
        pregunta = p.pregunta_actual
        ficha = POSTALES[pregunta.id]
        acierto = p.responder(self.elegida)
        self.confirmada = True
        for i, b in enumerate(self.opciones):
            correcta = i == pregunta.indice_correcto
            fallo = i == self.elegida and not correcta
            marca = "  ✓" if correcta else "  ×" if fallo else ""
            b.config(text=b.cget("text") + marca, state="disabled", disabledforeground=TINTA,
                     bg=ACIERTO if correcta else ERROR if fallo else PAPEL)
        self.estado.config(text=f"{p.alias}   /   {p.puntaje:03d} PTS")
        self.mensaje.config(text="Acierto · +10 puntos" if acierto else
                            "La respuesta correcta lleva una marca ✓.", fg=VERDE)
        ancho = self.der.winfo_reqwidth()
        rotulo(self.der, "AL DORSO", 9, ORO, TINTA, familia="Consolas").pack(fill="x", padx=10)
        rotulo(self.der, ficha.hallazgo, 11, BLANCO, TINTA,
               wraplength=max(145, ancho - 24)).pack(fill="x", padx=10, pady=4)
        boton(self.der, "Consultar fuente ↗", lambda: webbrowser.open(ficha.enlace),
              TINTA, ORO).pack(anchor="w", padx=8, pady=(0, 8))
        self.accion.config(text="Ver resultado  →" if p.numero_actual == p.total else
                           "Siguiente postal  →", command=self.avanzar)
        self.accion.focus_set()

    def avanzar(self):
        if not self.confirmada:
            return
        self.partida.siguiente()
        if self.partida.terminada:
            self.resultado()
        else:
            self.recorrido()

    def resultado(self):
        p = self.partida
        self.pantalla("final", "RECORRIDO COMPLETO")
        self.cartel("cumbre", "Andes colombianos", "Fin del recorrido")
        rotulo(self.izq, "CUADERNO COMPLETADO", 10, VERDE, familia="Consolas").pack(anchor="w")
        self.titulo(f"{p.alias}, así te fue.", 27)
        rotulo(self.izq, f"{p.puntaje} / {p.total * p.PUNTOS_POR_ACIERTO}", 34, VERDE,
               familia="Georgia", peso="bold").pack(anchor="w")
        rotulo(self.izq, f"{p.aciertos} aciertos    ·    {p.errores} errores", 13).pack(anchor="w")
        if not self.guardada:
            try:
                guardar_partida(p)
                self.guardada = True
            except ErrorAlmacenamiento as exc:
                rotulo(self.izq, str(exc), 10, "#973821", wraplength=325).pack(anchor="w")
                boton(self.izq, "Reintentar guardado", self.resultado).pack(anchor="w")
        if self.guardada:
            rotulo(self.izq, "Partida guardada", 10, MUTED).pack(anchor="w", pady=6)
        self.tabla(self.izq)
        boton(self.izq, "Volver a jugar  →", self.inicio).pack(anchor="w", pady=(12, 0))

    def tabla(self, parent):
        rotulo(parent, "Los cinco mejores", 15, familia="Georgia", peso="bold").pack(
            anchor="w", pady=(12, 5))
        try:
            registros = mejores_cinco(cargar_historial())
        except (ErrorAlmacenamiento, ValueError) as exc:
            rotulo(parent, str(exc), 10, "#973821", wraplength=310).pack(anchor="w")
            return
        for i, reg in enumerate(registros, 1):
            fila = tk.Frame(parent, bg=BLANCO, padx=8, pady=2)
            fila.pack(fill="x", pady=1)
            rotulo(fila, f"{i:02d}   {reg['alias']}", 10, TINTA, BLANCO).pack(side="left")
            rotulo(fila, f"{reg['puntaje']} pts", 10, VERDE, BLANCO,
                   familia="Consolas").pack(side="right")
        if not registros:
            rotulo(parent, "Tu partida puede inaugurar el ranking.", 11, MUTED).pack(anchor="w")

    def ranking(self):
        self.pantalla("ranking", "CLASIFICACIÓN")
        self.cartel("cumbre", "Andes colombianos", "Cuaderno de viajeros")
        self.tabla(self.izq)
        boton(self.izq, "←  Volver al inicio", self.inicio).pack(anchor="w", pady=18)
