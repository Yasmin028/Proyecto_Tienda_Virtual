"""
Ejecutar una vez: python update_images.py
Asocia las imágenes existentes en disco a los productos de la BD.
"""
import sqlite3, os

DB_PATH = os.path.join(os.path.dirname(__file__), "tritannova.db")

# ref del producto → ruta URL de la imagen (con espacios tal cual; el frontend usa encodeURI)
IMAGE_MAP = {
    # TECNOLOGÍA
    "HY300":        "/imagenes-productos/PROYECTOR HY300.webp",
    "SC03":         "/imagenes-productos/CAMARA DOBLE LENTE.webp",
    "WS-X18":       "/imagenes-productos/WS-X18- MINI RELOJ SMARTWATCH.webp",
    "HW18 CALL":    "/imagenes-productos/HW18 CALL RELOJ SMARTWATCH.webp",
    "B31":          "/imagenes-productos/BAFLES BLOUTHO.jpg",
    "B6S LED":      "/imagenes-productos/PARLANTE BOMBOX.webp",
    "BOX3":         "/imagenes-productos/PARLANTE BOMBOX.webp",
    "B30LDEMIC":    "/imagenes-productos/PARLANTE BOMBOX.webp",
    "B30LED":       "/imagenes-productos/PARLANTE BOMBOX.webp",
    "GP20251010-6": "/imagenes-productos/Base de tv.jpg",
    "BT12":         "/imagenes-productos/INTERCOMUNICADOR COMBO 2X1.jpg",
    # HOGAR
    "BA27":         "/imagenes-productos/ORGANIZADOR DE BAÑO.webp",
    "8013-6":       "/imagenes-productos/ZAPATERO 6 NIVELES.webp",
    "SL-1":         "/imagenes-productos/SILLA DE PLAYA.webp",
    "SA24":         "/imagenes-productos/PROYECTOR GALAXIA.webp",
    "RC053":        "/imagenes-productos/PROYECTOR GALAXIA.webp",
    "WY65":         "/imagenes-productos/ESCURRIDOR 3 NIVELES.jpg",
    # COCINA
    "WP-MK05":      "/imagenes-productos/MINI WAFLERA FORMA MICKEY MOUSE.jpg",
    "NB2183":       "/imagenes-productos/CONDIMENTEROGIRATORIO X6 EN VIDRIO.webp",
    "NB2388":       "/imagenes-productos/CONDIMENTEROGIRATORIO X6 EN VIDRIO.webp",
    # NB2388-1 "Condimentero Ruleta 18 Piezas" — sin foto exacta disponible
    "3073":         "/imagenes-productos/OLLA DE VIDRIO.webp",
    "JWT25918-1":   "/imagenes-productos/Juego De Cubiertos Tipo Huevo 24 Piezas.jpg",
    "1010":         "/imagenes-productos/JUEGO DE CUBIERTOS 24.webp",
    "45198":        "/imagenes-productos/MANDOLINA 15 EN 1 CORTADORA DE VERDURAS.jpg",
    "MO-48":        "/imagenes-productos/OWALA TERMO.jpg",
    "W-0806":       "/imagenes-productos/BOLSAS COMPRESION AL VACIO CON BOMBA.jpg",
    # SALUD
    "BA02":         "/imagenes-productos/Almohada ortopedica.webp",
    "BA03":         "/imagenes-productos/ALMOHADA ENTRE PIERNA.webp",
    "BA17":         "/imagenes-productos/MASAJEADOR CERVICAL.webp",
    "FZ-79":        "/imagenes-productos/RODILLERA.webp",
    "BA40":         "/imagenes-productos/ESTERILIZADOR DE CEPILLOS.webp",
    "10593":        "/imagenes-productos/MEDIAS DE COMPRESION.webp",
    "CH-11":        "/imagenes-productos/CORRECTOR DE POSTURA INTELIGENTE.jpg",
    "MASA-2":       "/imagenes-productos/MANTA CALEFACTORA.webp",
    "LS-207":       "/imagenes-productos/CALEFACTOR DE MANOS.webp",
    # BELLEZA
    "MG-7711":      "/imagenes-productos/DEPILADORA DE DAMA.webp",
    "HY-69":        "/imagenes-productos/MASAJEADOR PAPADA DIGITAL CON PANTALLA.jpg",
    "RCSM-22":      "/imagenes-productos/MASAJEADOR PAPADA DIGITAL CON PANTALLA.jpg",
    "LT-3002":      "/imagenes-productos/GORRO DE MIGRAÑA.webp",
    "LT-3002-1":    "/imagenes-productos/GORRO DE MIGRAÑA.webp",
    "GORRO3":       "/imagenes-productos/GORRO DE SATIN PARA DORMIR.webp",
    "YB-015":       "/imagenes-productos/COSMETIQUERA CON VIDRIO.webp",
    "X-3":          "/imagenes-productos/Cepillo Dientes Electrico Recargable 3 Cabezales Ultrasonido.webp",
    # EJERCICIOS
    "JT-003":       "/imagenes-productos/KIT DE BANDAS.webp",
    "MD-03":        "/imagenes-productos/KIT DE BANDAS.webp",
    "GIMS3":        "/imagenes-productos/BANDA ELASTICA EN.webp",
    # JUGUETERÍA
    "M25":          "/imagenes-productos/Consola Game Stick + Tv Box Tv Con Magis Tv.webp",
    "X2PLUS":       "/imagenes-productos/Consola Game Stick + Tv Box Tv Con Magis Tv.webp",
    # BEBÉS
    "1009":         "/imagenes-productos/PAÑALERA CON CAMBIADOR.webp",
    # MOTOS
    "BA19":         "/imagenes-productos/CANDADO PARA MOTO.webp",
    # MASCOTAS
    "LS-161":       "/imagenes-productos/FUENTE DE GATO.webp",
    "SISURT1":      "/imagenes-productos/SILLA DE CARRO PARA MASCOTA.webp",
    "ZS-005":       "/imagenes-productos/PELOTA INTERACTIVA.webp",
    # HERRAMIENTAS
    "BA38":         "/imagenes-productos/CONTADOR DE BILLETES.webp",
    # MALETAS
    "RCMO-38":      "/imagenes-productos/BOLSO MALETIN DEPORTIVO UNISEX.jpg",
}


def main():
    if not os.path.exists(DB_PATH):
        print(f"ERROR: No se encontro la BD en: {DB_PATH}")
        print("   Inicia el servidor una vez para crearla, luego vuelve a ejecutar este script.")
        return

    conn = sqlite3.connect(DB_PATH)
    cur  = conn.cursor()
    ok = 0
    miss = 0
    for ref, path in IMAGE_MAP.items():
        cur.execute("UPDATE products SET imagen=? WHERE ref=?", (path, ref))
        if cur.rowcount > 0:
            print(f"  OK  {ref}")
            ok += 1
        else:
            print(f"  --  {ref}  (no encontrado en BD)")
            miss += 1
    conn.commit()
    conn.close()
    print("\n" + "=" * 40)
    print(f"Actualizados  : {ok}")
    print(f"No encontrados: {miss}")
    print(f"Total mapeados: {len(IMAGE_MAP)}")


if __name__ == "__main__":
    main()
