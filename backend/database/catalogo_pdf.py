"""Catalogo curado de productos extraidos del PDF oficial Tri Titan Nova.

Cada producto:
- ref: codigo unico del catalogo
- nombre: nombre comercial
- color: variantes / colores disponibles
- precio: precio publico al mayor (COP)
- cat: slug de la categoria
- pdf_page: pagina del PDF de origen
- pdf_pos: posicion vertical en esa pagina (1-indexed despues de los headers)

Las imagenes se asocian via copy_catalog_images.py: cada producto recibe
la imagen extraida en `pdf_extracted/images/p{pdf_page}_{pdf_pos+offset}.{ext}`
y se renombra a `Catalogo/{ref}.jpeg`.
"""

CATEGORIES = [
    {"slug": "tecnologia",   "nombre": "Tecnologia",        "icono": "Tech",     "descripcion": "Gadgets, smartwatches, parlantes, camaras."},
    {"slug": "hogar",        "nombre": "Hogar",             "icono": "Home",     "descripcion": "Organizadores, lamparas, deco y limpieza."},
    {"slug": "cocina",       "nombre": "Cocina",            "icono": "Cook",     "descripcion": "Ollas, condimenteros, electrodomesticos."},
    {"slug": "belleza",      "nombre": "Belleza y Cuidado", "icono": "Beauty",   "descripcion": "Maquillaje, cuidado capilar y facial."},
    {"slug": "salud",        "nombre": "Salud y Masaje",    "icono": "Health",   "descripcion": "Masajeadores, soportes ortopedicos."},
    {"slug": "fitness",      "nombre": "Fitness",           "icono": "Fit",      "descripcion": "Bandas, rodilleras, equipos de ejercicio."},
    {"slug": "jugueteria",   "nombre": "Jugueteria",        "icono": "Toys",     "descripcion": "Pistolas hidrogel, juguetes, consolas."},
    {"slug": "bebes",        "nombre": "Bebes y Ninos",     "icono": "Baby",     "descripcion": "Corral, panalera, tapete, caminador."},
    {"slug": "mascotas",     "nombre": "Mascotas",          "icono": "Pets",     "descripcion": "Accesorios y juguetes para mascotas."},
    {"slug": "vehiculos",    "nombre": "Vehiculos y Motos", "icono": "Auto",     "descripcion": "Intercomunicador, soporte, candados."},
    {"slug": "iluminacion",  "nombre": "Iluminacion",       "icono": "Light",    "descripcion": "Luces navidenas, DJ, RGB, lamparas."},
    {"slug": "herramientas", "nombre": "Herramientas",      "icono": "Tools",    "descripcion": "Motosierras, maquinas de coser, compresores."},
    {"slug": "movilidad",    "nombre": "Movilidad Electrica", "icono": "EV",     "descripcion": "Patinetas y cuatrimotos electricas."},
]

# Cada producto: page, position_relativa_al_primer_producto (1=primer producto de la pagina)
PRODUCTS = [
    # ── PAGINA 1 ──
    {"ref": "HY300", "nombre": "Proyector HY300 Cilindro", "color": "Blanco", "precio": 165000, "cat": "tecnologia", "page": 1, "pos": 1, "descripcion": "Mini proyector portatil con WiFi y bluetooth, ideal para entretenimiento en casa."},
    {"ref": "BA02",  "nombre": "Almohada Gel Ortopedica", "color": "Blanco", "precio": 51000, "cat": "salud", "page": 1, "pos": 2, "descripcion": "Almohada cervical con gel refrescante. Alivia tensiones del cuello y mejora la postura al dormir."},
    {"ref": "BA27",  "nombre": "Organizador de Ducha 5 Piezas", "color": "Negro", "precio": 48000, "cat": "hogar", "page": 1, "pos": 3, "descripcion": "Set de 5 piezas para organizar el bano. Acabado metalico, instalacion adhesiva."},
    {"ref": "BA28",  "nombre": "Deshumidificador", "color": "Blanco", "precio": 120000, "cat": "hogar", "page": 1, "pos": 4, "descripcion": "Deshumidificador compacto, ideal para closets, banos y habitaciones pequenas."},

    # ── PAGINA 2 ──
    {"ref": "BA03",   "nombre": "Almohada Entre Piernas Corazon", "color": "Blanco", "precio": 15000, "cat": "salud", "page": 2, "pos": 1, "descripcion": "Almohada ergonomica para dormir de lado. Alivia presion en cadera y espalda baja."},
    {"ref": "BA13",   "nombre": "Espejo Retrovisor con Camara DVR Reversa", "color": "Negro", "precio": 57000, "cat": "vehiculos", "page": 2, "pos": 2, "descripcion": "Espejo retrovisor con doble camara DVR y reversa. Compatible con la mayoria de carros."},
    {"ref": "MY-371", "nombre": "Extractor de Leche Electrico", "color": "Blanco", "precio": 57000, "cat": "bebes", "page": 2, "pos": 3, "descripcion": "Extractor electrico de leche para madres. Multiples niveles de succion."},
    {"ref": "BA15",   "nombre": "Extractor de Leche Doble Digital", "color": "Transparente", "precio": 82500, "cat": "bebes", "page": 2, "pos": 4, "descripcion": "Extractor doble con pantalla digital. Eficiencia y comodidad en cada extraccion."},
    {"ref": "MY-373", "nombre": "Extractor de Leche Digital", "color": "Transparente", "precio": 105000, "cat": "bebes", "page": 2, "pos": 5, "descripcion": "Extractor digital premium con varios modos automaticos."},
    {"ref": "JT-003", "nombre": "Bandas Tubulares 11 Piezas", "color": "Colores", "precio": 18000, "cat": "fitness", "page": 2, "pos": 6, "descripcion": "Kit de 11 bandas elasticas para entrenamiento de fuerza y resistencia."},

    # ── PAGINA 3 ──
    {"ref": "FOLD03",   "nombre": "Tabla de Entrenamiento Push", "color": "Negra/Colores", "precio": 28500, "cat": "fitness", "page": 3, "pos": 1, "descripcion": "Tabla plegable para flexiones con codigo de colores por grupo muscular."},
    {"ref": "LS-161",   "nombre": "Fuente de Agua para Gato", "color": "Transparente", "precio": 45000, "cat": "mascotas", "page": 3, "pos": 2, "descripcion": "Fuente con filtro y flujo continuo. Hidratacion saludable para tu gato."},
    {"ref": "AS-08",    "nombre": "Cenicero Sin Humo", "color": "Negro", "precio": 21000, "cat": "hogar", "page": 3, "pos": 3, "descripcion": "Cenicero electronico con filtro que atrapa el humo y los olores."},
    {"ref": "BA42",    "nombre": "Secador Electrico de Zapatos", "color": "Blanco", "precio": 36000, "cat": "hogar", "page": 3, "pos": 4, "descripcion": "Secador con calor que elimina humedad y olores en cualquier tipo de calzado."},
    {"ref": "A9",      "nombre": "Mini Camara Espia A9", "color": "Negro", "precio": 15000, "cat": "tecnologia", "page": 3, "pos": 5, "descripcion": "Mini camara discreta con vision nocturna y deteccion de movimiento."},
    {"ref": "WP-MK05", "nombre": "Waflera Corazon", "color": "Negro", "precio": 28500, "cat": "cocina", "page": 3, "pos": 6, "descripcion": "Waflera en forma de corazon. Perfecta para desayunos especiales."},

    # ── PAGINA 4 ──
    {"ref": "73005",  "nombre": "Inflador de Globos Electrico", "color": "Rosado", "precio": 45000, "cat": "hogar", "page": 4, "pos": 1, "descripcion": "Inflador electrico portatil para fiestas y eventos. Doble boquilla."},
    {"ref": "BA17",   "nombre": "Masajeador Cervical Infrarrojo", "color": "Beige", "precio": 75000, "cat": "salud", "page": 4, "pos": 2, "descripcion": "Masajeador cervical con tecnologia infrarroja y vibracion. Alivia tension y dolor."},
    {"ref": "ZX-115", "nombre": "Dispensador de Agua Sencillo", "color": "Blanco", "precio": 10500, "cat": "cocina", "page": 4, "pos": 3, "descripcion": "Dispensador electrico para botellones. Practico y silencioso."},
    {"ref": "FZ-79",  "nombre": "Rodillera Calefactora", "color": "Negra", "precio": 21000, "cat": "salud", "page": 4, "pos": 4, "descripcion": "Rodillera con calor terapeutico. Ideal para lesiones, artritis o tendinitis."},
    {"ref": "45198",  "nombre": "Mandolina Rebanadora 15 Piezas", "color": "Acrilico", "precio": 28500, "cat": "cocina", "page": 4, "pos": 5, "descripcion": "Set 15 en 1 para rebanar, picar y rallar verduras y frutas."},
    {"ref": "BA40",   "nombre": "Esterilizador de Cepillos Dentales", "color": "Blanco", "precio": 18000, "cat": "salud", "page": 4, "pos": 6, "descripcion": "Esterilizador UV para cepillos dentales. Elimina bacterias y germenes."},

    # ── PAGINA 5 ──
    {"ref": "DRY25825-6", "nombre": "Radio Baofeng", "color": "Negro", "precio": 69000, "cat": "tecnologia", "page": 5, "pos": 1, "descripcion": "Radio portatil profesional de doble banda VHF/UHF con amplio rango de cobertura."},
    {"ref": "1009",       "nombre": "Panalera con Cambiador", "color": "Negro/Gris", "precio": 66000, "cat": "bebes", "page": 5, "pos": 2, "descripcion": "Bolso panalera con cambiador integrado, multiples compartimientos."},
    {"ref": "SC03",       "nombre": "Camara Doble Lente", "color": "Negra", "precio": 112500, "cat": "tecnologia", "page": 5, "pos": 3, "descripcion": "Camara digital con doble lente para fotos y videos en alta resolucion."},
    {"ref": "BA36",       "nombre": "Enchufe Inteligente WiFi", "color": "Blanco", "precio": 22500, "cat": "tecnologia", "page": 5, "pos": 4, "descripcion": "Enchufe inteligente controlado por app. Compatible con Alexa y Google Home."},
    {"ref": "BA43",       "nombre": "Bombillo Inteligente 9W", "color": "Blanco", "precio": 22500, "cat": "tecnologia", "page": 5, "pos": 5, "descripcion": "Bombillo LED RGB controlado por WiFi. Millones de colores y rutinas."},
    {"ref": "CZK-3668",   "nombre": "Compresor Candado Tipo Xiaomi", "color": "Negro", "precio": 67500, "cat": "vehiculos", "page": 5, "pos": 6, "descripcion": "Mini compresor portatil con manometro digital. Ideal para llantas de carro y moto."},

    # ── PAGINA 6 ──
    {"ref": "BA37", "nombre": "Marcadores Tipo Cuaderno X120 Piezas", "color": "Colores", "precio": 67500, "cat": "hogar", "page": 6, "pos": 1, "descripcion": "Set de 120 marcadores en estuche tipo cuaderno. Variedad de tonos."},
    {"ref": "BA09", "nombre": "Impresora PT-210 Portatil", "color": "Negra", "precio": 99000, "cat": "tecnologia", "page": 6, "pos": 2, "descripcion": "Mini impresora termica bluetooth. Imprime fotos y notas desde el celular."},
    {"ref": "BA19", "nombre": "Candado para Moto Disco", "color": "Azul/Rojo/Negro", "precio": 25500, "cat": "vehiculos", "page": 6, "pos": 3, "descripcion": "Candado antirrobo de disco para moto. Construccion en aleacion resistente."},
    {"ref": "BA38", "nombre": "Contador de Billetes Grande", "color": "Blanca", "precio": 300000, "cat": "tecnologia", "page": 6, "pos": 4, "descripcion": "Maquina profesional para conteo de billetes con deteccion UV."},
    {"ref": "BA10", "nombre": "Impresora X-Printer", "color": "Negra", "precio": 117000, "cat": "tecnologia", "page": 6, "pos": 5, "descripcion": "Impresora termica de tickets y recibos. Conexion USB y bluetooth."},
    {"ref": "BA07", "nombre": "Set de Ollas 13 Piezas", "color": "Negra", "precio": 60000, "cat": "cocina", "page": 6, "pos": 6, "descripcion": "Set completo de 13 piezas para cocina: ollas, sartenes y utensilios."},

    # ── PAGINA 7 ──
    {"ref": "BE44",  "nombre": "Corral Cuadrado para Bebe", "color": "Rojo/Azul", "precio": 127500, "cat": "bebes", "page": 7, "pos": 1, "descripcion": "Corral seguro para bebes con tela transpirable. Plegable y portatil."},
    {"ref": "LX-485","nombre": "Tapete Gateo de Bebe", "color": "Beige Estampado", "precio": 69000, "cat": "bebes", "page": 7, "pos": 2, "descripcion": "Tapete acolchado para gateo. Material seguro y antideslizante."},
    {"ref": "8013-6","nombre": "Zapatero 6 Niveles", "color": "Negro", "precio": 28500, "cat": "hogar", "page": 7, "pos": 3, "descripcion": "Zapatero de 6 niveles, capacidad para 18 pares. Estructura metalica."},
    {"ref": "SL-1",  "nombre": "Silla de Playa", "color": "Negro", "precio": 217500, "cat": "hogar", "page": 7, "pos": 4, "descripcion": "Silla plegable reclinable con reposacabezas. Ideal para playa o piscina."},
    {"ref": "A-522", "nombre": "Contenedor x7 de Granos (Promocion)", "color": "Acrilico", "precio": 30000, "cat": "cocina", "page": 7, "pos": 5, "descripcion": "Set de 7 contenedores hermeticos para granos. Promocion por imperfectos esteticos."},
    {"ref": "6026-4","nombre": "Zapatero Perchero 4 Niveles", "color": "Negro", "precio": 30000, "cat": "hogar", "page": 7, "pos": 6, "descripcion": "Mueble 2 en 1: perchero superior con zapatero de 4 niveles."},

    # ── PAGINA 8 ──
    {"ref": "ORGNE8","nombre": "Estante Organizador de Ollas", "color": "Negro", "precio": 36000, "cat": "cocina", "page": 8, "pos": 1, "descripcion": "Estante metalico para colgar y organizar ollas y utensilios de cocina."},
    {"ref": "GW-258","nombre": "Organizador de Maquillaje 360°", "color": "Acrilico", "precio": 28500, "cat": "belleza", "page": 8, "pos": 2, "descripcion": "Organizador giratorio 360° para maquillaje y accesorios. Multiples compartimientos."},
    {"ref": "RH-6668","nombre": "Maquina Quita Horquillas", "color": "Negro", "precio": 54000, "cat": "belleza", "page": 8, "pos": 3, "descripcion": "Removedora electrica de horquillas y nudos del cabello. Indolora."},
    {"ref": "MD-03", "nombre": "Kit de Bandas Elasticas x5", "color": "Colores", "precio": 7500, "cat": "fitness", "page": 8, "pos": 4, "descripcion": "Pack de 5 bandas con diferentes resistencias para entrenamiento."},
    {"ref": "JD-2252","nombre": "Ejercitador de Suelo Pelvico", "color": "Rosado/Morado", "precio": 19500, "cat": "fitness", "page": 8, "pos": 5, "descripcion": "Ejercitador para fortalecer suelo pelvico. Util en pos parto y kegel."},
    {"ref": "W-0806","nombre": "Kit de Bolsas al Vacio x5", "color": "Transparente", "precio": 21000, "cat": "hogar", "page": 8, "pos": 6, "descripcion": "5 bolsas al vacio para optimizar espacio en armarios y maletas. Incluye bomba."},

    # ── PAGINA 9 ──
    {"ref": "COSMO2", "nombre": "Cauterizador de Verrugas", "color": "Rosado", "precio": 36000, "cat": "belleza", "page": 9, "pos": 1, "descripcion": "Plumon cauterizador para verrugas y lunares. Indoloro y de uso domestico."},
    {"ref": "COSMNE", "nombre": "Aerografo Profesional", "color": "Rosado/Negro", "precio": 75000, "cat": "belleza", "page": 9, "pos": 2, "descripcion": "Aerografo recargable para maquillaje y manicure. Bateria incluida."},
    {"ref": "SISURT1","nombre": "Silla de Carro para Mascota", "color": "Gris/Negro/Rosado/Rojo/Azul", "precio": 52500, "cat": "mascotas", "page": 9, "pos": 3, "descripcion": "Silla segura de carro para mascotas pequenas. Estructura acolchada."},
    {"ref": "JX-2020B","nombre": "Estufa Electrica 2 Puestos", "color": "Blanca", "precio": 52500, "cat": "cocina", "page": 9, "pos": 4, "descripcion": "Estufa portatil de 2 puestos. Ideal para apartamentos o cabanas."},
    {"ref": "JUG-1",  "nombre": "Bateria Interactiva Infantil", "color": "Colores", "precio": 172500, "cat": "jugueteria", "page": 9, "pos": 5, "descripcion": "Bateria musical infantil con luces, sonidos y modos de juego."},
    {"ref": "GORRO3", "nombre": "Gorro de Satin para Cabello", "color": "Amarillo/Verde/Azul/Gris/Negro/Vino/Rojo/Blanco", "precio": 6000, "cat": "belleza", "page": 9, "pos": 6, "descripcion": "Gorro de satin para cuidado del cabello durante la noche."},

    # ── PAGINA 10 ──
    {"ref": "LZ-006A","nombre": "Alta Frecuencia Facial", "color": "Blanco", "precio": 49500, "cat": "belleza", "page": 10, "pos": 1, "descripcion": "Aparato de alta frecuencia para tratamientos faciales y capilares."},
    {"ref": "3210",   "nombre": "Luces Espejo Hollywood", "color": "Blanco", "precio": 22500, "cat": "iluminacion", "page": 10, "pos": 2, "descripcion": "Kit de luces LED para espejo de maquillaje estilo Hollywood."},
    {"ref": "MG-7711","nombre": "Depiladora de Dama 4 en 1", "color": "Rosado", "precio": 36000, "cat": "belleza", "page": 10, "pos": 3, "descripcion": "Depiladora multifuncion: cejas, axilas, piernas y zona facial."},
    {"ref": "GIMS3",  "nombre": "Banda Elastica en Tela x3", "color": "Colores", "precio": 12000, "cat": "fitness", "page": 10, "pos": 4, "descripcion": "Set de 3 bandas en tela antideslizante para gluteos y piernas."},
    {"ref": "LS-207", "nombre": "Calefactor de Manos USB", "color": "Gris", "precio": 39000, "cat": "tecnologia", "page": 10, "pos": 5, "descripcion": "Calentador de manos recargable USB. Tambien funciona como powerbank."},
    {"ref": "MASA-2", "nombre": "Manta Calefactora Electrica", "color": "Gris", "precio": 60000, "cat": "hogar", "page": 10, "pos": 6, "descripcion": "Manta termica electrica con varios niveles de temperatura."},

    # ── PAGINA 11 ──
    {"ref": "PRO-WAX100","nombre": "Olla de Cera Profesional ProWax", "color": "Rosado", "precio": 36000, "cat": "belleza", "page": 11, "pos": 1, "descripcion": "Calentador de cera profesional con control de temperatura."},
    {"ref": "LT-3002",   "nombre": "Gorro de Migrana 360°", "color": "Negro", "precio": 18000, "cat": "salud", "page": 11, "pos": 2, "descripcion": "Mascara gel frio/calor para migrana, cobertura total 360°."},
    {"ref": "LT-3002-1", "nombre": "Gorro de Migrana 180°", "color": "Negro", "precio": 12000, "cat": "salud", "page": 11, "pos": 3, "descripcion": "Mascara gel para migrana, cobertura 180°. Reutilizable."},
    {"ref": "HY40",      "nombre": "Dispositivo para Dormir", "color": "Blanco", "precio": 30000, "cat": "salud", "page": 11, "pos": 4, "descripcion": "Dispositivo de sueno con microcorriente que ayuda a conciliar el sueno."},
    {"ref": "68",        "nombre": "Humidificador Base de Madera", "color": "Madera", "precio": 55500, "cat": "hogar", "page": 11, "pos": 5, "descripcion": "Humidificador con base de madera y luces LED ambiente."},
    {"ref": "3073",      "nombre": "Olla de Vidrio con Oreja", "color": "Vidrio", "precio": 34500, "cat": "cocina", "page": 11, "pos": 6, "descripcion": "Olla de vidrio templado con asa. Apta para horno y microondas."},

    # ── PAGINA 12 ──
    {"ref": "YB-015",       "nombre": "Cosmetiquera con Espejo", "color": "Negro/Rosado", "precio": 66000, "cat": "belleza", "page": 12, "pos": 1, "descripcion": "Cosmetiquera portatil con espejo iluminado LED."},
    {"ref": "SIX2",         "nombre": "Sofa Inflable con Reposapies", "color": "Beige/Azul", "precio": 64500, "cat": "hogar", "page": 12, "pos": 2, "descripcion": "Sofa inflable comodo con reposapies. Ideal para sala o exterior."},
    {"ref": "ZG-1129",      "nombre": "Set de Tarros Organizadores x7", "color": "Acrilico", "precio": 60000, "cat": "cocina", "page": 12, "pos": 3, "descripcion": "7 tarros hermeticos con dispensador giratorio para granos y cereales."},
    {"ref": "DYR25825-35",  "nombre": "Mini Bicicleta Estatica", "color": "Cromada", "precio": 100500, "cat": "fitness", "page": 12, "pos": 4, "descripcion": "Bicicleta estatica de pedales para ejercicio en casa u oficina."},
    {"ref": "DRY25825-25",  "nombre": "Piedras Volcanicas para Masaje", "color": "Negras", "precio": 114000, "cat": "salud", "page": 12, "pos": 5, "descripcion": "Set de piedras volcanicas calientes para masaje profesional."},
    {"ref": "GP20251010-6", "nombre": "Base de TV de 14 a 55 Pulgadas", "color": "Negro", "precio": 27000, "cat": "tecnologia", "page": 12, "pos": 6, "descripcion": "Soporte universal de pared para TV de 14 a 55 pulgadas."},

    # ── PAGINA 13 ──
    {"ref": "GP251010-10","nombre": "Masajeador Calor/Frio Alargado", "color": "Negro", "precio": 64500, "cat": "salud", "page": 13, "pos": 1, "descripcion": "Masajeador electrico con funciones calor y frio, varios cabezales."},
    {"ref": "JWT25918-1", "nombre": "Cubiertos x24 Forma Huevo Diamantado", "color": "Negro/Oro/Plateado", "precio": 100500, "cat": "cocina", "page": 13, "pos": 2, "descripcion": "Set premium de 24 cubiertos en estuche diamantado con forma de huevo."},
    {"ref": "HD-7067",    "nombre": "Espatula Facial Ultrasonido", "color": "Blanca", "precio": 18000, "cat": "belleza", "page": 13, "pos": 3, "descripcion": "Espatula ultrasonica para limpieza facial profunda."},
    {"ref": "8028",       "nombre": "Cojin Masajeador Lumbar", "color": "Cafe", "precio": 42000, "cat": "salud", "page": 13, "pos": 4, "descripcion": "Cojin para masaje lumbar con calor y vibracion. Uso en silla o cama."},
    {"ref": "RH320",      "nombre": "Masajeador Facial Gun", "color": "Plateado", "precio": 51000, "cat": "belleza", "page": 13, "pos": 5, "descripcion": "Pistola masajeadora facial. Reafirma y reduce hinchazon."},
    {"ref": "RC-04",      "nombre": "Masajeador Calor Plus Frio", "color": "Negro", "precio": 60000, "cat": "salud", "page": 13, "pos": 6, "descripcion": "Masajeador profesional con tecnologia de contraste calor/frio."},

    # ── PAGINA 14 ──
    {"ref": "SF-400",  "nombre": "Balanza Gramera Digital SF-400", "color": "Blanca", "precio": 13500, "cat": "cocina", "page": 14, "pos": 1, "descripcion": "Balanza de precision para cocina, joyeria y laboratorio."},
    {"ref": "RECEP-3", "nombre": "Conservador de Hierbas", "color": "Blanco", "precio": 12000, "cat": "cocina", "page": 14, "pos": 2, "descripcion": "Recipiente especial para mantener hierbas frescas por mas tiempo."},
    {"ref": "TED280",  "nombre": "Tendedero Timbre una Cuerda", "color": "Plateado", "precio": 19500, "cat": "hogar", "page": 14, "pos": 3, "descripcion": "Tendedero retractil de pared con tope automatico."},
    {"ref": "ZS-005",  "nombre": "Pelota Interactiva de Gato", "color": "Rosada/Azul", "precio": 7500, "cat": "mascotas", "page": 14, "pos": 4, "descripcion": "Pelota inteligente con movimiento erratico para jugar con tu gato."},
    {"ref": "BGNE5",   "nombre": "Juego Didactico de Bingo", "color": "Multicolor", "precio": 63000, "cat": "jugueteria", "page": 14, "pos": 5, "descripcion": "Bingo familiar completo con bombo, fichas y cartones."},
    {"ref": "RC-206",  "nombre": "Soporte Almohada de Cuello", "color": "Rosada/Azul", "precio": 24000, "cat": "salud", "page": 14, "pos": 6, "descripcion": "Almohada cervical con soporte. Ideal para viajes y oficina."},

    # ── PAGINA 15 ──
    {"ref": "L36LED",     "nombre": "Luces DJ LED", "color": "Negro", "precio": 43500, "cat": "iluminacion", "page": 15, "pos": 1, "descripcion": "Luces DJ con 36 LEDs RGB. Activacion por sonido y multiples patrones."},
    {"ref": "TOAX2",      "nombre": "Toalla Secado de Cabello", "color": "Beige/Verde/Lila/Rosada", "precio": 6000, "cat": "belleza", "page": 15, "pos": 2, "descripcion": "Toalla microfibra de secado rapido para el cabello."},
    {"ref": "YS-MJ24",    "nombre": "Mascara Hombre Arana", "color": "Roja", "precio": 97500, "cat": "jugueteria", "page": 15, "pos": 3, "descripcion": "Mascara coleccionable hombre arana con detalles realistas."},
    {"ref": "3704",       "nombre": "Medias Pantalon Termicas", "color": "Beige/Gris", "precio": 24000, "cat": "hogar", "page": 15, "pos": 4, "descripcion": "Medias pantalon termicas felpa interna para clima frio."},
    {"ref": "6026-5",     "nombre": "Zapatero Perchero 5 Niveles", "color": "Negro", "precio": 36000, "cat": "hogar", "page": 15, "pos": 5, "descripcion": "Mueble 2 en 1: perchero con zapatero de 5 niveles."},

    # ── PAGINA 16 ──
    {"ref": "DRY258025-53","nombre": "Marcadores x80 Piezas", "color": "Colores", "precio": 30000, "cat": "hogar", "page": 16, "pos": 1, "descripcion": "Set de 80 marcadores de colores en estuche organizador."},
    {"ref": "DRY25825-54", "nombre": "Marcadores x120 Piezas", "color": "Colores", "precio": 45000, "cat": "hogar", "page": 16, "pos": 2, "descripcion": "Set de 120 marcadores de colores en estuche organizador."},
    {"ref": "DRY25825-55", "nombre": "Marcadores x168 Piezas", "color": "Colores", "precio": 67500, "cat": "hogar", "page": 16, "pos": 3, "descripcion": "Set de 168 marcadores de colores en estuche organizador."},
    {"ref": "DRY25825-56", "nombre": "Marcadores x262 Piezas", "color": "Colores", "precio": 102000, "cat": "hogar", "page": 16, "pos": 4, "descripcion": "Set premium de 262 marcadores en estuche tipo cuaderno."},
    {"ref": "1010",        "nombre": "Juego de Cubiertos x24 Piezas", "color": "Plateado/Oro/Dorado", "precio": 57000, "cat": "cocina", "page": 16, "pos": 5, "descripcion": "Set de 24 cubiertos elegantes. Perfecto para regalo."},
    {"ref": "JST25910-2",  "nombre": "Bascula de 40kg", "color": "Cromada", "precio": 117000, "cat": "cocina", "page": 16, "pos": 6, "descripcion": "Bascula colgante digital de hasta 40kg. Para equipaje, pesca o cocina."},

    # ── PAGINA 17 ──
    {"ref": "FZ-78",   "nombre": "Hombrera Termica", "color": "Negro", "precio": 22500, "cat": "salud", "page": 17, "pos": 1, "descripcion": "Soporte termico para hombro con calor terapeutico."},
    {"ref": "RC-211",  "nombre": "Mini Masajeador Facial Gun", "color": "Negro", "precio": 25500, "cat": "belleza", "page": 17, "pos": 2, "descripcion": "Mini pistola masajeadora facial recargable USB."},
    {"ref": "NB2388-1","nombre": "Condimentero Ruleta 18 Piezas", "color": "Negro", "precio": 57000, "cat": "cocina", "page": 17, "pos": 3, "descripcion": "Set giratorio de 18 condimenteros con estructura organizadora."},
    {"ref": "XM888",   "nombre": "Lampara Tunel para Mosquitos", "color": "Blanca", "precio": 22500, "cat": "hogar", "page": 17, "pos": 4, "descripcion": "Trampa LED para mosquitos. Eficaz y silenciosa."},
    {"ref": "F215",    "nombre": "Limpiador de Oidos con Camara", "color": "Blanco", "precio": 25500, "cat": "salud", "page": 17, "pos": 5, "descripcion": "Otoscopio con camara HD WiFi. Ideal para limpieza segura del oido."},
    {"ref": "BD-705",  "nombre": "Cepillo Lavado de Autos", "color": "Blanco", "precio": 60000, "cat": "vehiculos", "page": 17, "pos": 6, "descripcion": "Cepillo electrico recargable para lavado profesional de autos."},

    # ── PAGINA 18 ──
    {"ref": "GB-8001","nombre": "Calefactor de Carro 12V", "color": "Negro", "precio": 31500, "cat": "vehiculos", "page": 18, "pos": 1, "descripcion": "Calefactor automotriz 12V con base giratoria."},
    {"ref": "NB2183", "nombre": "Condimentero Giratorio x6", "color": "Vidrio", "precio": 37500, "cat": "cocina", "page": 18, "pos": 2, "descripcion": "Set giratorio de 6 condimenteros en vidrio con base de madera."},
    {"ref": "RC-228", "nombre": "Chupo de Frutas para Bebe", "color": "Silicona", "precio": 4500, "cat": "bebes", "page": 18, "pos": 3, "descripcion": "Chupete de silicona para alimentar al bebe con frutas frescas."},
    {"ref": "X-3",    "nombre": "Cepillo Electrico Dental", "color": "Rosado/Negro/Blanco", "precio": 15000, "cat": "salud", "page": 18, "pos": 4, "descripcion": "Cepillo de dientes electrico con cabezal reemplazable."},
    {"ref": "10593",  "nombre": "Medias de Compresion", "color": "Negra/Beige", "precio": 12000, "cat": "salud", "page": 18, "pos": 5, "descripcion": "Medias de compresion graduada para mejorar circulacion."},
    {"ref": "EN01841","nombre": "Molino de Pimienta y Sal x2", "color": "Vidrio", "precio": 67500, "cat": "cocina", "page": 18, "pos": 6, "descripcion": "Set de 2 molinillos electricos en vidrio con luz LED."},

    # ── PAGINA 19 ──
    {"ref": "HX-601", "nombre": "Hombrera Termica Nuevo Diseno", "color": "Negra", "precio": 60000, "cat": "salud", "page": 19, "pos": 1, "descripcion": "Hombrera termica de nueva generacion con control de temperatura."},
    {"ref": "TL-353", "nombre": "Parrilla BBQ Electrica", "color": "Negra", "precio": 49500, "cat": "cocina", "page": 19, "pos": 2, "descripcion": "Parrilla electrica antiadherente para asados en interior."},
    {"ref": "JCW-8-2","nombre": "Molino de Carne Manual", "color": "Metalico", "precio": 49500, "cat": "cocina", "page": 19, "pos": 3, "descripcion": "Molino manual robusto para carnes y vegetales."},
    {"ref": "NB2388", "nombre": "Set Condimentero Metalico", "color": "Metalico", "precio": 63000, "cat": "cocina", "page": 19, "pos": 4, "descripcion": "Set de condimenteros con base metalica y tarros en vidrio."},
    {"ref": "PA-610", "nombre": "Hervidor de Huevos Electrico Gallina", "color": "Amarillo", "precio": 25500, "cat": "cocina", "page": 19, "pos": 5, "descripcion": "Hervidor electrico de huevos con forma de gallina. Capacidad 7 huevos."},
    {"ref": "JRM-010A","nombre": "Filtro de Agua 7 Niveles", "color": "Blanco", "precio": 22500, "cat": "cocina", "page": 19, "pos": 6, "descripcion": "Filtro de agua de grifo con 7 niveles de purificacion."},

    # ── PAGINA 20 ──
    {"ref": "B31",      "nombre": "Parlante Bombox B31", "color": "Negro", "precio": 217500, "cat": "tecnologia", "page": 20, "pos": 1, "descripcion": "Parlante bombox potente con bluetooth, USB y luces LED."},
    {"ref": "M25",      "nombre": "Consola de Juegos Tipo PS-5", "color": "Blanca", "precio": 315000, "cat": "jugueteria", "page": 20, "pos": 2, "descripcion": "Consola de videojuegos con multiples juegos preinstalados y 2 controles."},
    {"ref": "ZL-S2PRO", "nombre": "Patineta Electrica S2 Pro", "color": "Azul", "precio": 795000, "cat": "movilidad", "page": 20, "pos": 3, "descripcion": "Patineta electrica de alto rendimiento. Hasta 25 km/h."},
    {"ref": "ZL-02",    "nombre": "Patineta Electrica ZL-02", "color": "Rojo/Blanco/Gris", "precio": 645000, "cat": "movilidad", "page": 20, "pos": 4, "descripcion": "Patineta electrica con buena autonomia para uso diario."},
    {"ref": "ZL-6.5",   "nombre": "Patineta Electrica 6.5", "color": "Negro/Azul", "precio": 525000, "cat": "movilidad", "page": 20, "pos": 5, "descripcion": "Hoverboard de 6.5 pulgadas con luces LED y bluetooth."},
    {"ref": "ZL-BS65",  "nombre": "Malumeta Electrica BS65", "color": "Blanco/Negro", "precio": 525000, "cat": "movilidad", "page": 20, "pos": 6, "descripcion": "Patineta electrica autoequilibrante. Diversion segura."},

    # ── PAGINA 21 ──
    {"ref": "ZL-KDC02", "nombre": "Mini Kart Electrico", "color": "Negro/Rojo", "precio": 1950000, "cat": "movilidad", "page": 21, "pos": 1, "descripcion": "Mini kart electrico recreativo para ninos y jovenes."},
    {"ref": "MZ-333",   "nombre": "Kit Maquillaje Ninas Unicornio", "color": "Multicolor", "precio": 187500, "cat": "jugueteria", "page": 21, "pos": 2, "descripcion": "Kit completo de maquillaje y accesorios tematica unicornio."},
    {"ref": "ST-303A",  "nombre": "Juguete Sorpresa Rainbocorns", "color": "Multicolor", "precio": 102000, "cat": "jugueteria", "page": 21, "pos": 3, "descripcion": "Huevo sorpresa coleccionable Rainbocorns con muneco y accesorios."},
    {"ref": "WS-X18",   "nombre": "Mini Reloj Smartwatch", "color": "Multicolor", "precio": 90000, "cat": "tecnologia", "page": 21, "pos": 4, "descripcion": "Mini smartwatch infantil con multiples funciones."},
    {"ref": "HW18-CALL","nombre": "Reloj Smartwatch con Llamadas", "color": "Negro/Plateado", "precio": 315000, "cat": "tecnologia", "page": 21, "pos": 5, "descripcion": "Smartwatch premium con funcion de llamadas, salud y deportes."},
    {"ref": "C96",      "nombre": "Reloj Smartwatch C96", "color": "Negro/Plateado", "precio": 247500, "cat": "tecnologia", "page": 21, "pos": 6, "descripcion": "Smartwatch C96 con monitoreo de salud y notificaciones."},

    # ── PAGINA 22 ──
    {"ref": "I80",      "nombre": "Reloj Smartwatch I80", "color": "Negro", "precio": 117000, "cat": "tecnologia", "page": 22, "pos": 1, "descripcion": "Smartwatch I80 deportivo con multiples funciones."},
    {"ref": "8008",     "nombre": "Perchero Zapatero Doble", "color": "Negro", "precio": 30000, "cat": "hogar", "page": 22, "pos": 2, "descripcion": "Perchero doble nivel para entrada o habitacion."},
    {"ref": "3361",     "nombre": "Juego de Tiro Pelota Flotante", "color": "Multicolor", "precio": 82500, "cat": "jugueteria", "page": 22, "pos": 3, "descripcion": "Juego de punteria con pistola de aire y pelotas flotantes."},
    {"ref": "G616-AK", "nombre": "Pistola Hidrogel Grande AK-47", "color": "Colores", "precio": 82500, "cat": "jugueteria", "page": 22, "pos": 4, "descripcion": "Pistola de hidrogel tipo AK-47 tamano grande. Diversion segura al aire libre."},
    {"ref": "G950-AK", "nombre": "Pistola Hidrogel Pequena AK-47", "color": "Colores", "precio": 63000, "cat": "jugueteria", "page": 22, "pos": 5, "descripcion": "Pistola de hidrogel tipo AK-47 tamano pequeno."},
    {"ref": "SRO79B",  "nombre": "Pistola Hidrogel Mediana", "color": "Colores", "precio": 97500, "cat": "jugueteria", "page": 22, "pos": 6, "descripcion": "Pistola de hidrogel tamano mediano. Bateria recargable."},

    # ── PAGINA 23 ──
    {"ref": "G613-VEC","nombre": "Pistola Hidrogel Vector", "color": "Colores", "precio": 102000, "cat": "jugueteria", "page": 23, "pos": 1, "descripcion": "Replica vector con sistema hidrogel automatico."},
    {"ref": "G519-7B", "nombre": "Pistola Hidrogel Mediana G519", "color": "Multicolor", "precio": 157500, "cat": "jugueteria", "page": 23, "pos": 2, "descripcion": "Pistola hidrogel premium con diseno realista."},
    {"ref": "G312",    "nombre": "Pistola Hidrogel Pequena G312", "color": "Colores", "precio": 67500, "cat": "jugueteria", "page": 23, "pos": 3, "descripcion": "Pistola hidrogel compacta para diversion segura."},
    {"ref": "G918",    "nombre": "Pistola Hidrogel G918", "color": "Colores", "precio": 70500, "cat": "jugueteria", "page": 23, "pos": 4, "descripcion": "Pistola hidrogel con diseno deportivo y diferentes patrones."},
    {"ref": "G713",    "nombre": "Pistola Mini Hidrogel G713", "color": "Colores", "precio": 72000, "cat": "jugueteria", "page": 23, "pos": 5, "descripcion": "Mini pistola hidrogel facil de cargar y usar."},
    {"ref": "G360",    "nombre": "Pistola Mini Hidrogel G360", "color": "Colores", "precio": 67500, "cat": "jugueteria", "page": 23, "pos": 6, "descripcion": "Mini pistola hidrogel con multiples colores disponibles."},

    # ── PAGINA 24 ──
    {"ref": "RC031",  "nombre": "Set Utensilios de Cocina", "color": "Gris/Rosado", "precio": 36000, "cat": "cocina", "page": 24, "pos": 1, "descripcion": "Set de utensilios de silicona resistentes al calor."},
    {"ref": "RC-8",   "nombre": "Triciclo con Cachos", "color": "Amarillo/Rojo/Blanco", "precio": 127500, "cat": "bebes", "page": 24, "pos": 2, "descripcion": "Triciclo infantil con manijas decorativas tipo cachos."},
    {"ref": "DM-03",  "nombre": "Triciclo con Baston Guia", "color": "Rojo/Blanco", "precio": 127500, "cat": "bebes", "page": 24, "pos": 3, "descripcion": "Triciclo con baston de empuje para padres. Asiento ajustable."},
    {"ref": "X2PLUS", "nombre": "Consola de Juegos X2 Plus", "color": "Negro", "precio": 124500, "cat": "jugueteria", "page": 24, "pos": 4, "descripcion": "Consola retro con cientos de juegos clasicos preinstalados."},
    {"ref": "XB01",   "nombre": "Luces RGB 5 Metros + Control", "color": "Multicolor", "precio": 19500, "cat": "iluminacion", "page": 24, "pos": 5, "descripcion": "Tira LED RGB de 5 metros con control remoto y musica."},
    {"ref": "YL01",   "nombre": "Luces LED 20cm 200 Leds Alambre", "color": "Calida", "precio": 25500, "cat": "iluminacion", "page": 24, "pos": 6, "descripcion": "Alambre luminoso con 200 LEDs calidos. Decoracion versatil."},

    # ── PAGINA 25 ──
    {"ref": "BS06-NIEVE","nombre": "Luces Navidenas Muneco de Nieve", "color": "Calida/Multicolor", "precio": 60000, "cat": "iluminacion", "page": 25, "pos": 1, "descripcion": "Luces navidenas decoracion muneco de nieve."},
    {"ref": "BS04",     "nombre": "Luces Navidenas Varios Disenos", "color": "Calida", "precio": 37500, "cat": "iluminacion", "page": 25, "pos": 2, "descripcion": "Luces navidenas decorativas con varios disenos."},
    {"ref": "XB07",     "nombre": "Proyector Navideno Bombillo", "color": "Calida/Multicolor", "precio": 22500, "cat": "iluminacion", "page": 25, "pos": 3, "descripcion": "Proyector bombillo con efectos navidenos."},
    {"ref": "BS01",     "nombre": "Luces Navidenas Cascada 3 Metros", "color": "Calida", "precio": 24000, "cat": "iluminacion", "page": 25, "pos": 4, "descripcion": "Luces cascada efecto lluvia, 3 metros."},
    {"ref": "XB05",     "nombre": "Luces Navidenas Tipo Arbol", "color": "Multicolor", "precio": 25500, "cat": "iluminacion", "page": 25, "pos": 5, "descripcion": "Luces navidenas con forma de arbol decorativo."},
    {"ref": "XB02",     "nombre": "Luces Navidenas Solares 120 Luces", "color": "Calida", "precio": 37500, "cat": "iluminacion", "page": 25, "pos": 6, "descripcion": "Cadena solar con 120 LEDs. Carga automatica de dia."},

    # ── PAGINA 26 ──
    {"ref": "XB04",      "nombre": "Luces Navidenas Rama Solar", "color": "Calida", "precio": 19500, "cat": "iluminacion", "page": 26, "pos": 1, "descripcion": "Luces solares con forma de rama. Decoracion exterior."},
    {"ref": "XB03",      "nombre": "Luces Navidenas 200 LEDs Cable", "color": "Calida", "precio": 25500, "cat": "iluminacion", "page": 26, "pos": 2, "descripcion": "Cadena de 200 LEDs calidos para decoracion navidena."},
    {"ref": "963",       "nombre": "Caminador 3 en 1 Bebe", "color": "Rojo", "precio": 157500, "cat": "bebes", "page": 26, "pos": 3, "descripcion": "Caminador convertible 3 en 1 con bandeja de juegos."},
    {"ref": "3688-CARRO","nombre": "Carro Loco Acrobatico", "color": "Multicolor", "precio": 112500, "cat": "jugueteria", "page": 26, "pos": 4, "descripcion": "Carro a control remoto con giros y acrobacias 360°."},
    {"ref": "JD155-21A", "nombre": "Carro Loco 360°", "color": "Multicolor", "precio": 87000, "cat": "jugueteria", "page": 26, "pos": 5, "descripcion": "Carro acrobatico con luces y movimientos especiales."},
    {"ref": "YW-164",    "nombre": "Hockey de Mesa", "color": "Multicolor", "precio": 33000, "cat": "jugueteria", "page": 26, "pos": 6, "descripcion": "Mesa de hockey portatil. Diversion familiar."},

    # ── PAGINA 27 ──
    {"ref": "1018-4",  "nombre": "Tren Navideno Decorativo", "color": "Multicolor", "precio": 82500, "cat": "iluminacion", "page": 27, "pos": 1, "descripcion": "Tren electrico navideno con luz y sonido."},
    {"ref": "699-128A","nombre": "Tren Navideno Arbol", "color": "Multicolor", "precio": 112500, "cat": "iluminacion", "page": 27, "pos": 2, "descripcion": "Tren navideno con base de arbol. Recorrido en pista circular."},
    {"ref": "KB135",   "nombre": "Inflador de Globos Juguete", "color": "Multicolor", "precio": 37500, "cat": "jugueteria", "page": 27, "pos": 3, "descripcion": "Maquina infantil para inflar globos. Incluye paquete de globos."},
    {"ref": "LSD192",  "nombre": "Pelota Basta 3.0", "color": "Multicolor", "precio": 39000, "cat": "jugueteria", "page": 27, "pos": 4, "descripcion": "Pelota inteligente Basta 3.0 con sensores de movimiento."},
    {"ref": "777-409G","nombre": "Cesta de Basket Infantil", "color": "Multicolor", "precio": 97500, "cat": "jugueteria", "page": 27, "pos": 5, "descripcion": "Cesta de baloncesto con altura ajustable para ninos."},
    {"ref": "H812",    "nombre": "Carpa Infantil con Luces", "color": "Rosado", "precio": 120000, "cat": "jugueteria", "page": 27, "pos": 6, "descripcion": "Carpa de juego para ninos con tira de luces LED interior."},

    # ── PAGINA 28 ──
    {"ref": "B6S-LED",  "nombre": "Bombox B6S LED", "color": "Negro", "precio": 100500, "cat": "tecnologia", "page": 28, "pos": 1, "descripcion": "Parlante bombox B6S con luces LED y bluetooth."},
    {"ref": "BOX3",     "nombre": "Bombox BOX3", "color": "Negro", "precio": 112500, "cat": "tecnologia", "page": 28, "pos": 2, "descripcion": "Parlante bombox BOX3, sonido potente y portabilidad."},
    {"ref": "B30LDEMIC","nombre": "Bombox B30 con Microfono", "color": "Negro", "precio": 225000, "cat": "tecnologia", "page": 28, "pos": 3, "descripcion": "Bombox B30 LED MIC. Incluye microfono inalambrico para karaoke."},
    {"ref": "B30LED",   "nombre": "Bombox B30 LED", "color": "Negro", "precio": 180000, "cat": "tecnologia", "page": 28, "pos": 4, "descripcion": "Bombox B30 LED de alta potencia. Bateria de larga duracion."},
    {"ref": "W-038",    "nombre": "Peluche Tik Tok", "color": "Multicolor", "precio": 57000, "cat": "jugueteria", "page": 28, "pos": 5, "descripcion": "Peluche viral tipo TikTok. Suave y coleccionable."},
    {"ref": "933",      "nombre": "Carro para Nino con Manija", "color": "Rojo/Azul", "precio": 390000, "cat": "bebes", "page": 28, "pos": 6, "descripcion": "Carro montable para nino con manija de empuje para padres."},

    # ── PAGINA 29 ──
    {"ref": "ATV-05E","nombre": "Cuatrimoto Bateria 36V 25km/h", "color": "Multicolor", "precio": 3000000, "cat": "movilidad", "page": 29, "pos": 1, "descripcion": "Cuatrimoto electrica para ninos. Bateria 36V, velocidad hasta 25 km/h."},
    {"ref": "BT12",   "nombre": "Intercomunicador de Moto BT12", "color": "Negro", "precio": 45000, "cat": "vehiculos", "page": 29, "pos": 2, "descripcion": "Intercomunicador bluetooth para casco de moto."},
    {"ref": "WY65",   "nombre": "Escurridor Platero 65cm Sencillo", "color": "Negro", "precio": 43500, "cat": "cocina", "page": 29, "pos": 3, "descripcion": "Escurridor de platos amplio de 65cm con bandeja de drenaje."},
    {"ref": "504",    "nombre": "Video Camara 3 en 1 DVR Carro", "color": "Negro", "precio": 64500, "cat": "vehiculos", "page": 29, "pos": 4, "descripcion": "Camara DVR 3 en 1 para vehiculo con grabacion HD."},
    {"ref": "RC-026", "nombre": "Soporte Holder Moto Cremallera", "color": "Negro", "precio": 19500, "cat": "vehiculos", "page": 29, "pos": 5, "descripcion": "Soporte para celular tipo cremallera para moto."},
    {"ref": "YH6604-B","nombre": "Perchero 4 Niveles 65cm", "color": "Negro", "precio": 40500, "cat": "hogar", "page": 29, "pos": 6, "descripcion": "Perchero compacto de 4 niveles, 65cm de alto."},

    # ── PAGINA 30 ──
    {"ref": "L11",   "nombre": "Sujetador de Ninos para Moto", "color": "Azul/Rosado/Fucsia/Verde/Amarillo", "precio": 18000, "cat": "vehiculos", "page": 30, "pos": 1, "descripcion": "Arnes de seguridad para llevar ninos en moto."},
    {"ref": "ROKU-1","nombre": "Roku Express Ultima Generacion", "color": "Negro", "precio": 102000, "cat": "tecnologia", "page": 30, "pos": 2, "descripcion": "Dispositivo Roku Express ultima generacion para streaming."},
    {"ref": "RC-67", "nombre": "Cepillo Vapor Capilar con Masaje", "color": "Negro", "precio": 24000, "cat": "belleza", "page": 30, "pos": 3, "descripcion": "Cepillo electrico capilar con vapor y masaje para crecimiento."},
    {"ref": "RC-65", "nombre": "Lapiz 4 en 1 Maquillaje", "color": "Multicolor", "precio": 15000, "cat": "belleza", "page": 30, "pos": 4, "descripcion": "Lapiz multifuncion 4 en 1 para cejas, ojos y labios."},
    {"ref": "RCSM-22","nombre": "Masajeador Reductor de Papada", "color": "Negro/Blanco", "precio": 28500, "cat": "belleza", "page": 30, "pos": 5, "descripcion": "Masajeador para reducir papada y tonificar cuello."},
    {"ref": "HY-69", "nombre": "Masajeador de Papada Digital", "color": "Blanco", "precio": 37500, "cat": "belleza", "page": 30, "pos": 6, "descripcion": "Masajeador digital con pantalla para tratamiento de papada."},

    # ── PAGINA 31 ──
    {"ref": "L08",   "nombre": "Antironquidos Magnetico", "color": "Negro", "precio": 9000, "cat": "salud", "page": 31, "pos": 1, "descripcion": "Dispositivo nasal magnetico que reduce ronquidos."},
    {"ref": "CRC-27","nombre": "Filtro para Llave de Agua", "color": "Blanco", "precio": 6000, "cat": "cocina", "page": 31, "pos": 2, "descripcion": "Filtro purificador acoplable a la llave del fregadero."},
    {"ref": "KC-1103","nombre": "Sarten Electrico 3 Puestos", "color": "Negro", "precio": 87000, "cat": "cocina", "page": 31, "pos": 3, "descripcion": "Sarten electrico multiusos de 3 puestos. Antiadherente."},
    {"ref": "CRC-34","nombre": "Carro de Mercado en Plastico", "color": "Negro/Verde/Gris", "precio": 114000, "cat": "hogar", "page": 31, "pos": 4, "descripcion": "Carro de mercado plegable con compartimientos en plastico resistente."},
    {"ref": "RC-59", "nombre": "Descorchador de Vino a Pila", "color": "Negro", "precio": 28500, "cat": "cocina", "page": 31, "pos": 5, "descripcion": "Sacacorchos electrico a pilas. Practico para fiestas."},
    {"ref": "RC-51", "nombre": "Table Mate II Mesa Portatil", "color": "Blanca", "precio": 60000, "cat": "hogar", "page": 31, "pos": 6, "descripcion": "Mesa auxiliar portatil con altura e inclinacion ajustables."},

    # ── PAGINA 32 ──
    {"ref": "3001",  "nombre": "Brasier Faja de Espalda", "color": "Beige/Negro/Blanco", "precio": 22500, "cat": "salud", "page": 32, "pos": 1, "descripcion": "Brasier faja con soporte de espalda. Mejora postura."},
    {"ref": "TEND-TECHO","nombre": "Tendedero de Ropa de Techo 5 Tubos", "color": "Blanco", "precio": 97500, "cat": "hogar", "page": 32, "pos": 2, "descripcion": "Tendedero de techo con 5 tubos extensibles. Maximiza espacio."},
    {"ref": "CH-11", "nombre": "Corrector de Postura Chaleco", "color": "Negro", "precio": 12000, "cat": "salud", "page": 32, "pos": 3, "descripcion": "Chaleco corrector unisex ajustable para mejorar postura."},
    {"ref": "SM-202A","nombre": "Maquina de Coser Sencilla", "color": "Blanca", "precio": 34500, "cat": "herramientas", "page": 32, "pos": 4, "descripcion": "Maquina de coser portatil sencilla. Ideal para arreglos rapidos."},
    {"ref": "SM-202", "nombre": "Maquina de Coser con Tabla", "color": "Blanca", "precio": 48000, "cat": "herramientas", "page": 32, "pos": 5, "descripcion": "Maquina de coser con tabla de extension. Mas estabilidad."},
    {"ref": "KC-87-1","nombre": "Mini Motosierra Electrica 1 Bateria 4\"", "color": "Negra", "precio": 72000, "cat": "herramientas", "page": 32, "pos": 6, "descripcion": "Mini motosierra electrica recargable, 4 pulgadas, 1 bateria."},

    # ── PAGINA 33 ──
    {"ref": "KC-87-2","nombre": "Mini Motosierra Electrica 2 Baterias 4\"", "color": "Negra", "precio": 94500, "cat": "herramientas", "page": 33, "pos": 1, "descripcion": "Mini motosierra electrica recargable con 2 baterias. Mayor autonomia."},
    {"ref": "YQ01",   "nombre": "Ducha Portatil Recargable", "color": "Plateada", "precio": 34500, "cat": "vehiculos", "page": 33, "pos": 2, "descripcion": "Ducha portatil recargable USB para camping o viajes."},
    {"ref": "MO-48",  "nombre": "Termo de Agua con Capsula 650ml", "color": "Rosado/Azul/Naranja/Amarillo", "precio": 40500, "cat": "cocina", "page": 33, "pos": 3, "descripcion": "Termo de 650ml con compartimiento para capsulas o medicamentos."},
    {"ref": "RCMO-38","nombre": "Bolso de Viaje Convertible 2 en 1", "color": "Beige/Rosado/Negra", "precio": 79500, "cat": "hogar", "page": 33, "pos": 4, "descripcion": "Bolso de viaje convertible. Funciona como mochila o bolso de mano."},
    {"ref": "MO-35",  "nombre": "Lampara LED Arte Espacial Geometrica", "color": "Multicolor", "precio": 102000, "cat": "iluminacion", "page": 33, "pos": 5, "descripcion": "Lampara decorativa LED con disenos geometricos espaciales."},
    {"ref": "MO-54",  "nombre": "Lampara Astronauta en la Luna LED", "color": "Multicolor", "precio": 117000, "cat": "iluminacion", "page": 33, "pos": 6, "descripcion": "Lampara decorativa con figura de astronauta sobre la luna."},

    # ── PAGINA 34 ──
    {"ref": "SA24",  "nombre": "Proyector Galaxia Marciano", "color": "Multicolor", "precio": 117000, "cat": "iluminacion", "page": 34, "pos": 1, "descripcion": "Proyector de galaxia con efectos marcianos. Crea un cielo estelar."},
    {"ref": "RC053", "nombre": "Proyector Galaxia Nebulosa Perro", "color": "Negro", "precio": 100500, "cat": "iluminacion", "page": 34, "pos": 2, "descripcion": "Proyector con forma de perro que proyecta nebulosas y galaxia."},
    {"ref": "RC044", "nombre": "Organizador de Carro", "color": "Gris", "precio": 45000, "cat": "vehiculos", "page": 34, "pos": 3, "descripcion": "Organizador para asiento trasero del carro. Multiples bolsillos."},
]
