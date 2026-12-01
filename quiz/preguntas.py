"""Preguntas del recorrido y fichas ilustradas que se revelan al responder."""
from dataclasses import dataclass

from quiz.modelo import Pregunta


@dataclass(frozen=True)
class Postal:
    imagen: str
    lugar: str
    titulo: str
    tema: str
    hallazgo: str
    fuente: str
    enlace: str


BANCO_PREGUNTAS = [
    Pregunta(
        1, "¿Qué le da a Caño Cristales ese rojo que parece tinta bajo el agua?",
        ["Arcilla que baja por los rápidos","Una planta que crece en el lecho","Cristales de hierro en las rocas","Huevos diminutos de un crustáceo"], 1,
    ),
    Pregunta(
        2, "En Tierradentro tallaron tumbas bajo tierra. ¿Qué lugar de la vida cotidiana recrearon en su interior?",
        ["El patio de un mercado","Un taller de cerámica","El interior de una casa","Una terraza de cultivo"], 2,
    ),
    Pregunta(
        3, "La biblioteca de Luis Soriano llegó a las veredas a lomo de dos burros. ¿Qué nombres forman una palabra al juntarlos?",
        ["Alfa y Beto","Sol y Dado","Mar y Tina","Cara y Melo"], 0,
    ),
    Pregunta(
        4, "Si deshicieras la trenza de un sombrero vueltiao tradicional, ¿qué fibra encontrarías?",
        ["Fique","Palma de iraca","Hoja de plátano","Caña flecha"], 3,
    ),
    Pregunta(
        5, "En una mina de La Guajira aparecieron vértebras de un animal de unos 13 metros. ¿Qué se movía por allí hace 60 millones de años?",
        ["Un cocodrilo marino","Una serpiente gigante","Un tiburón de río","Un lagarto de cuello largo"], 1,
    ),
    Pregunta(
        6, "En San Basilio de Palenque, ¿en qué momento se reúnen las voces para el lumbalú?",
        ["Al celebrar la primera cosecha","Al recibir a un recién nacido","Al despedir a quien ha muerto","Al inaugurar una casa"], 2,
    ),
    Pregunta(
        7, "Mira debajo de las teclas de una marimba de chonta. ¿Qué hace resonar cada nota en su construcción tradicional?",
        ["Un tubo de guadua","Una cuerda de fique","Un cuenco de arcilla","Una lámina de cobre"], 0,
    ),
    Pregunta(
        8, "Tal vez hoy pagaste con su retrato. ¿Qué animal aparece en la moneda colombiana de mil pesos de la familia de 2012?",
        ["Una tortuga carey","Una rana dorada","Un manatí del Caribe","Una tortuga caguama"], 3,
    ),
    Pregunta(
        9, "Los maestros del barniz de Pasto recortan figuras en láminas finísimas de color. ¿De dónde sale el material de esas láminas?",
        ["De la cera de una abeja nativa","De la resina del mopa-mopa","De arcilla del volcán Galeras","De escamas de peces de río"], 1,
    ),
    Pregunta(
        10, "Un guácharo vuela en una cueva sin luz. ¿Cómo detecta una pared antes de chocar?",
        ["Roza la roca con las alas","Sigue el calor de la pared","Emite chasquidos y escucha el eco","Detecta la humedad con el pico"], 2,
    ),
]

POSTALES = {
    1: Postal(
        "cano", "La Macarena · Meta", "Un río de colores", "Naturaleza",
        "El rojo está vivo. Lo produce la planta acuática Macarenia clavigera, que crece adherida a las rocas del cauce.",
        "Colombia Travel", "https://colombia.travel/es/la-macarena/asombrate-con-cano-cristales",
    ),
    2: Postal(
        "tierradentro", "Inzá · Cauca", "Bajo las montañas", "Arqueología",
        "En el Cauca se puede bajar por escaleras talladas en roca y encontrar columnas y pinturas que evocan las viviendas de quienes construyeron estas tumbas.",
        "UNESCO", "https://whc.unesco.org/es/list/743/",
    ),
    3: Postal(
        "biblioburro", "La Gloria · Magdalena", "Lecturas en camino", "Ingenio rural",
        "Di «Alfa, Beto» en voz alta. Con estos dos burros, el maestro Luis Soriano llevó libros a niños de las veredas del Magdalena.",
        "Proimágenes Colombia", "https://proimagenescolombia.com/secciones/cine_colombiano/peliculas_colombianas/pelicula_plantilla.php?id_pelicula=1900",
    ),
    4: Postal(
        "zenu", "Caribe · Territorio zenú", "Una fibra, dos colores", "Tejido",
        "Las artesanas y los artesanos zenúes trenzan tiras claras y oscuras de caña flecha. El dibujo del sombrero nace en el tejido.",
        "Artesanías de Colombia", "https://artesaniasdecolombia.com.co/PortalAC/Productos/sombrero-vueltiao-19-sin-pega_42",
    ),
    5: Postal(
        "cerrejon", "El Cerrejón · La Guajira", "Antes del desierto", "Paleontología",
        "Era Titanoboa. Sus vértebras fósiles permitieron estimar el tamaño de esta serpiente, que habitó una selva tropical donde hoy está El Cerrejón.",
        "Smithsonian Institution", "https://www.si.edu/newsdesk/releases/world-s-largest-snake-discovered-fossilized-rainforest",
    ),
    6: Postal(
        "palenque", "San Basilio de Palenque · Bolívar", "Memoria cantada", "Tradición oral",
        "El lumbalú es un rito funerario de la comunidad palenquera. El canto acompaña el duelo y la despedida de la persona fallecida.",
        "Ministerio de las Culturas", "https://www.mincultura.gov.co/direcciones/patrimonio-y-memoria/Documents/01-espacio-cultural-de-san-basilio-de-palenque-PES.pdf",
    ),
    7: Postal(
        "marimba", "Litoral Pacífico sur", "La madera que canta", "Acústica",
        "Cada tecla de madera tiene debajo un tubo de guadua. El aire del tubo vibra y refuerza el sonido que empezó al golpear la tecla.",
        "Ministerio de Educación", "https://contenidos.mineducacion.gov.co/ntg/men/archivos/Referentes_Calidad/Modelos_Flexibles/Secundaria_Activa/Guias_del_estudiante/Educacion_Artistica/ART_Musica.pdf",
    ),
    8: Postal(
        "moneda", "Colombia · Colección de bolsillo", "Un país en el bolsillo", "Diseño",
        "La protagonista de la moneda es la tortuga caguama. En el metal se distinguen el caparazón y las líneas que representan el agua que la rodea.",
        "Banco de la República", "https://banrep.gov.co/es/billetes-monedas/moneda-1000",
    ),
    9: Postal(
        "pasto", "Pasto · Nariño", "Color a pulso", "Artes y oficios",
        "La resina de mopa-mopa se trabaja, se tiñe y se estira hasta formar láminas. El artesano recorta las figuras y las aplica sobre el objeto de madera.",
        "Ministerio de las Culturas", "https://www.mincultura.gov.co/direcciones/patrimonio-y-memoria/Documents/PES-barniz-mopa-mopa.pdf",
    ),
    10: Postal(
        "guacharos", "Cueva de los Guácharos", "Navegar a oscuras", "Bioacústica",
        "El guácharo tiene una habilidad poco común entre las aves. El eco de sus propios chasquidos le permite orientarse incluso en la oscuridad de una cueva.",
        "Historia natural del guácharo", "https://portal-cct.com/blobs/cct/30/2021/4/2011_Historia_natural_Steatornis_caripensis_Venegas-_1.pdf",
    ),
}

