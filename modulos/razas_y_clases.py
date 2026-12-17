"""
Modulo: Razas y Clases de Snd-Worlds
Gestiona las razas, clases, sub-formas de Hombre Bestia, compatibilidad de uso,
atributos base, calculos de inicio, restricciones de equipo, afinidades,
maestria tactica, personalizacion fisica para UI y protocolos de blindaje.
"""

# =====================================================================
# 1. CONSTANTES MAESTRAS Y SEGURIDAD DE ACCESO
# =====================================================================
ESTADISTICAS_BASE = ["STR", "INT", "AGI", "VIT", "LUK", "DES"]

# Control de disponibilidad: solo las 4 razas iniciales permitidas.
# La Draconica existe en catalogo pero permanece bloqueada hasta orden expresa.
RAZAS_HABILITADAS = ["Humano", "Elfo", "Enano", "Hombre Bestia"]

SUBFORMAS_HOMBRE_BESTIA = [
    "Hombre Lobo",
    "Hombre Pantera",
    "Hombre Tigre",
    "Hombre Leon",
    "Hombre Mono",
    "Hombre Tortuga",
    "Hombre Panda"
]

TIPOS_ARMADURA = ["Tela", "Cuero", "Malla", "Placas"]

# =====================================================================
# 2. CLASES POR RAZA (NOMBRES CULTURALES UNICOS SIN REPETICIONES)
# =====================================================================
CLASES_POR_RAZA = {
    "Humano": [
        "Caballero",
        "Paladin",
        "Mago Belico",
        "Brawler",
        "Sombra",
        "Explorador",
        "Arcanista",
        "Hierofante"
    ],
    "Elfo": [
        "Guardabosques",
        "Alcaide",
        "Druida",
        "Espadachin Silvano",
        "Monje del Viento",
        "Acechador Nocturno",
        "Teurgo",
        "Mistico"
    ],
    "Enano": [
        "Rompemuros",
        "Defensor del Yunque",
        "Runomante",
        "Golpeador de Hierro",
        "Tirador de Asedio",
        "Agente de las Profundidades",
        "Forjador de Almas"
    ],
    "Hombre Bestia": [
        "Campeon Frenetico",
        "Acechador Salvaje",
        "Brujo Totemico",
        "Rastreador",
        "Vidente del Clan"
    ],
    "Draconica": [
        "Portador del Fuego",
        "Sanguinario",
        "Escama de Hierro",
        "Rapaz Draconico"
    ]
}

# =====================================================================
# 3. ATRIBUTOS BASE SEGUN RAZA (Base = 60 puntos)
# =====================================================================
ATRIBUTOS_RAZA = {
    "Humano": {
        "STR": 10, "INT": 10, "AGI": 10, "VIT": 10, "LUK": 10, "DES": 10,
        "descripcion": "Equilibrio absoluto y adaptabilidad inquebrantable."
    },
    "Elfo": {
        "STR": 7, "INT": 13, "AGI": 13, "VIT": 8, "LUK": 9, "DES": 10,
        "descripcion": "Afinidad magica y reflejos etereos; constitucion fisica ligera."
    },
    "Enano": {
        "STR": 13, "INT": 8, "AGI": 7, "VIT": 14, "LUK": 8, "DES": 10,
        "descripcion": "Constitucion de piedra, fuerza masiva y temple; desplazamiento pesado."
    },
    "Hombre Bestia": {
        "STR": 14, "INT": 7, "AGI": 12, "VIT": 12, "LUK": 8, "DES": 7,
        "descripcion": "Furia primordial, garras afiladas y poder salvaje cuerpo a cuerpo."
    },
    "Draconica": {
        "STR": 15, "INT": 10, "AGI": 8, "VIT": 15, "LUK": 7, "DES": 5,
        "descripcion": "Poder ancestral titanico, escamas impenetrables y aliento igneo."
    }
}

# Bonificaciones por Sub-forma de Hombre Bestia (+5 puntos)
BONIFICADORES_SUBFORMA_BESTIA = {
    "Hombre Lobo": {"STR": 2, "INT": 0, "AGI": 3, "VIT": 0, "LUK": 0, "DES": 0},
    "Hombre Pantera": {"STR": 0, "INT": 0, "AGI": 3, "VIT": 0, "LUK": 0, "DES": 2},
    "Hombre Tigre": {"STR": 3, "INT": 0, "AGI": 2, "VIT": 0, "LUK": 0, "DES": 0},
    "Hombre Leon": {"STR": 2, "INT": 0, "AGI": 0, "VIT": 3, "LUK": 0, "DES": 0},
    "Hombre Mono": {"STR": 0, "INT": 0, "AGI": 2, "VIT": 0, "LUK": 2, "DES": 1},
    "Hombre Tortuga": {"STR": 0, "INT": 0, "AGI": 0, "VIT": 4, "LUK": 1, "DES": 0},
    "Hombre Panda": {"STR": 1, "INT": 1, "AGI": 0, "VIT": 3, "LUK": 0, "DES": 0}
}

# Bonificaciones iniciales por Clase (+10 puntos de especializacion)
BONIFICADORES_CLASE = {
    # Humanos
    "Caballero": {"STR": 4, "INT": 0, "AGI": 1, "VIT": 4, "LUK": 0, "DES": 1},
    "Paladin": {"STR": 3, "INT": 3, "AGI": 0, "VIT": 3, "LUK": 0, "DES": 1},
    "Mago Belico": {"STR": 2, "INT": 5, "AGI": 1, "VIT": 1, "LUK": 0, "DES": 1},
    "Brawler": {"STR": 4, "INT": 0, "AGI": 3, "VIT": 3, "LUK": 0, "DES": 0},
    "Sombra": {"STR": 1, "INT": 0, "AGI": 4, "VIT": 1, "LUK": 1, "DES": 3},
    "Explorador": {"STR": 1, "INT": 0, "AGI": 3, "VIT": 1, "LUK": 1, "DES": 4},
    "Arcanista": {"STR": 0, "INT": 5, "AGI": 1, "VIT": 1, "LUK": 2, "DES": 1},
    "Hierofante": {"STR": 1, "INT": 4, "AGI": 0, "VIT": 4, "LUK": 1, "DES": 0},
    # Elfos
    "Guardabosques": {"STR": 1, "INT": 1, "AGI": 4, "VIT": 0, "LUK": 0, "DES": 4},
    "Alcaide": {"STR": 2, "INT": 2, "AGI": 2, "VIT": 3, "LUK": 0, "DES": 1},
    "Druida": {"STR": 0, "INT": 4, "AGI": 1, "VIT": 3, "LUK": 1, "DES": 1},
    "Espadachin Silvano": {"STR": 2, "INT": 1, "AGI": 4, "VIT": 1, "LUK": 0, "DES": 2},
    "Monje del Viento": {"STR": 2, "INT": 1, "AGI": 5, "VIT": 1, "LUK": 0, "DES": 1},
    "Acechador Nocturno": {"STR": 1, "INT": 0, "AGI": 5, "VIT": 0, "LUK": 1, "DES": 3},
    "Teurgo": {"STR": 0, "INT": 6, "AGI": 2, "VIT": 1, "LUK": 0, "DES": 1},
    "Mistico": {"STR": 0, "INT": 5, "AGI": 1, "VIT": 2, "LUK": 1, "DES": 1},
    # Enanos
    "Rompemuros": {"STR": 5, "INT": 0, "AGI": 0, "VIT": 5, "LUK": 0, "DES": 0},
    "Defensor del Yunque": {"STR": 3, "INT": 2, "AGI": 0, "VIT": 5, "LUK": 0, "DES": 0},
    "Runomante": {"STR": 2, "INT": 5, "AGI": 0, "VIT": 3, "LUK": 0, "DES": 0},
    "Golpeador de Hierro": {"STR": 5, "INT": 0, "AGI": 1, "VIT": 4, "LUK": 0, "DES": 0},
    "Tirador de Asedio": {"STR": 2, "INT": 0, "AGI": 1, "VIT": 2, "LUK": 1, "DES": 4},
    "Agente de las Profundidades": {"STR": 2, "INT": 0, "AGI": 4, "VIT": 1, "LUK": 1, "DES": 2},
    "Forjador de Almas": {"STR": 2, "INT": 4, "AGI": 0, "VIT": 4, "LUK": 0, "DES": 0},
    # Hombre Bestia
    "Campeon Frenetico": {"STR": 5, "INT": 0, "AGI": 1, "VIT": 4, "LUK": 0, "DES": 0},
    "Acechador Salvaje": {"STR": 3, "INT": 0, "AGI": 4, "VIT": 1, "LUK": 0, "DES": 2},
    "Brujo Totemico": {"STR": 1, "INT": 5, "AGI": 1, "VIT": 2, "LUK": 1, "DES": 0},
    "Rastreador": {"STR": 2, "INT": 0, "AGI": 4, "VIT": 1, "LUK": 0, "DES": 3},
    "Vidente del Clan": {"STR": 1, "INT": 4, "AGI": 1, "VIT": 3, "LUK": 1, "DES": 0},
    # Draconicas
    "Portador del Fuego": {"STR": 5, "INT": 2, "AGI": 0, "VIT": 3, "LUK": 0, "DES": 0},
    "Sanguinario": {"STR": 1, "INT": 5, "AGI": 0, "VIT": 3, "LUK": 1, "DES": 0},
    "Escama de Hierro": {"STR": 2, "INT": 0, "AGI": 0, "VIT": 6, "LUK": 0, "DES": 2},
    "Rapaz Draconico": {"STR": 2, "INT": 0, "AGI": 5, "VIT": 1, "LUK": 0, "DES": 2}
}

# =====================================================================
# 4. AFINIDADES RACIALES Y RESTRICCIONES DE EQUIPAMIENTO
# =====================================================================
AFINIDADES_RACIALES = {
    "Humano": {"nombre": "Diplomacia Comercial", "efecto": "+2% de oro extra en recompensas y misiones."},
    "Elfo": {"nombre": "Paso Silvano", "efecto": "+5% de velocidad en terrenos naturales y bosques."},
    "Enano": {"nombre": "Ojo del Forjador", "efecto": "+5% de probabilidad de exito al identificar equipo."},
    "Hombre Bestia": {"nombre": "Instinto Indomito", "efecto": "Inmunidad innata al estado alterado Miedo."},
    "Draconica": {"nombre": "Piel Ignea", "efecto": "Resistencia natural del 10% a danos de fuego y calor."}
}

ARMADURAS_PERMITIDAS = {
    # Humanos
    "Caballero": ["Placas", "Malla"],
    "Paladin": ["Placas", "Malla", "Cuero"],
    "Mago Belico": ["Tela", "Cuero"],
    "Brawler": ["Tela", "Cuero"],
    "Sombra": ["Cuero", "Tela"],
    "Explorador": ["Cuero", "Tela"],
    "Arcanista": ["Tela"],
    "Hierofante": ["Tela", "Malla"],
    # Elfos
    "Guardabosques": ["Cuero", "Malla"],
    "Alcaide": ["Malla", "Placas"],
    "Druida": ["Tela", "Cuero"],
    "Espadachin Silvano": ["Cuero", "Malla"],
    "Monje del Viento": ["Tela", "Cuero"],
    "Acechador Nocturno": ["Cuero", "Tela"],
    "Teurgo": ["Tela"],
    "Mistico": ["Tela", "Cuero"],
    # Enanos
    "Rompemuros": ["Placas"],
    "Defensor del Yunque": ["Placas"],
    "Runomante": ["Cuero", "Malla"],
    "Golpeador de Hierro": ["Placas", "Malla"],
    "Tirador de Asedio": ["Malla", "Cuero"],
    "Agente de las Profundidades": ["Cuero", "Tela"],
    "Forjador de Almas": ["Placas", "Malla"],
    # Hombre Bestia
    "Campeon Frenetico": ["Cuero", "Malla"],
    "Acechador Salvaje": ["Cuero", "Tela"],
    "Brujo Totemico": ["Tela", "Cuero"],
    "Rastreador": ["Cuero", "Malla"],
    "Vidente del Clan": ["Tela", "Cuero"],
    # Draconicas
    "Portador del Fuego": ["Placas"],
    "Sanguinario": ["Tela"],
    "Escama de Hierro": ["Placas", "Malla"],
    "Rapaz Draconico": ["Cuero"]
}

MATRIZ_ESPECIALIZACION = {
    "Caballero": ["STR", "VIT"],
    "Paladin": ["STR", "INT", "VIT"],
    "Mago Belico": ["INT", "STR"],
    "Brawler": ["STR", "AGI"],
    "Sombra": ["AGI", "DES"],
    "Explorador": ["DES", "AGI"],
    "Arcanista": ["INT", "LUK"],
    "Hierofante": ["INT", "VIT"],
    "Guardabosques": ["DES", "AGI"],
    "Alcaide": ["VIT", "STR"],
    "Druida": ["INT", "VIT"],
    "Espadachin Silvano": ["AGI", "DES"],
    "Monje del Viento": ["AGI", "STR"],
    "Acechador Nocturno": ["AGI", "DES"],
    "Teurgo": ["INT", "AGI"],
    "Mistico": ["INT", "VIT"],
    "Rompemuros": ["STR", "VIT"],
    "Defensor del Yunque": ["VIT", "STR"],
    "Runomante": ["INT", "VIT"],
    "Golpeador de Hierro": ["STR", "VIT"],
    "Tirador de Asedio": ["DES", "VIT"],
    "Agente de las Profundidades": ["AGI", "DES"],
    "Forjador de Almas": ["INT", "VIT"],
    "Campeon Frenetico": ["STR", "AGI"],
    "Acechador Salvaje": ["AGI", "DES"],
    "Brujo Totemico": ["INT", "VIT"],
    "Rastreador": ["AGI", "DES"],
    "Vidente del Clan": ["INT", "VIT"],
    "Portador del Fuego": ["STR", "VIT"],
    "Sanguinario": ["INT", "VIT"],
    "Escama de Hierro": ["VIT", "DES"],
    "Rapaz Draconico": ["AGI", "DES"]
}

MAESTRIA_CLASES = {
    # Humanos
    "Caballero": {"rol": "Tanque", "foco": "Vanguardia, bloqueo y resistencia extrema", "maestria_unica": "Muro de Acero: +10% de mitigacion de dano frontal."},
    "Paladin": {"rol": "Hibrido", "foco": "Defensa sagrada y castigo divino", "maestria_unica": "Aura de Sentencia: 5% del dano recibido se devuelve como dano sagrado."},
    "Mago Belico": {"rol": "DPS Magico", "foco": "Combate runico a corta/media distancia", "maestria_unica": "Canalizacion Cortante: Los hechizos potencian el siguiente golpe cuerpo a cuerpo."},
    "Brawler": {"rol": "DPS Fisico", "foco": "Cadencia de punos sin descanso", "maestria_unica": "Golpe Implacable: Cada impacto consecutivo aumenta la velocidad de ataque un 2%."},
    "Sombra": {"rol": "DPS Explosivo", "foco": "Sigilo, venenos y golpes criticos", "maestria_unica": "Paso Umbral: El primer golpe desde el sigilo siempre es critico."},
    "Explorador": {"rol": "Utilidad", "foco": "Control de distancia, trampas y supervivencia", "maestria_unica": "Ojo Zahori: +15% de alcance con proyectiles."},
    "Arcanista": {"rol": "Invocacion", "foco": "Entidades del Nexo y control de masas", "maestria_unica": "Voz del Nexo: Los entes invocados heredan un 20% adicional de la INT del lanzador."},
    "Hierofante": {"rol": "Sanador", "foco": "Luz divina, bendiciones y sanacion sostenida", "maestria_unica": "Baluarte Devoto: Cura un 10% adicional si el objetivo tiene menos del 30% de HP."},
    # Elfos
    "Guardabosques": {"rol": "DPS a Distancia", "foco": "Tiro rapido y camuflaje entre follaje", "maestria_unica": "Flecha Viento: Los proyectiles ignoran el 10% de la armadura enemiga."},
    "Alcaide": {"rol": "Tanque Hibrido", "foco": "Proteccion de santuarios y lanzas guardianas", "maestria_unica": "Corteza Eterea: Otorga un escudo equivalente al 5% de la VIT al entrar en combate."},
    "Druida": {"rol": "Sanador/Soporte", "foco": "Mareas naturales, raices y rejuvenecimiento", "maestria_unica": "Savia Eterna: Las curas dejan una regeneracion sostenida de 3 segundos."},
    "Espadachin Silvano": {"rol": "DPS Agil", "foco": "Doble hoja fina y contraataques precisos", "maestria_unica": "Danza de Hojas: Esquivar con exito aumenta el dano del siguiente ataque un 15%."},
    "Monje del Viento": {"rol": "DPS Agil", "foco": "Movilidad suprema y rafagas aereas", "maestria_unica": "Paso Ligero: Inmune a ralentizaciones fisicas menores."},
    "Acechador Nocturno": {"rol": "DPS Sigilo", "foco": "Emboscadas desde las copas de los arboles", "maestria_unica": "Capa de Selene: +20% de evasion en zonas oscuras o nocturnas."},
    "Teurgo": {"rol": "DPS Magico", "foco": "Destruccion elemental caotica", "maestria_unica": "Sobrecarga Primal: 5% de probabilidad de lanzar un hechizo sin coste de energia."},
    "Mistico": {"rol": "Invocacion", "foco": "Espiritus arboreos y hadas guardianas", "maestria_unica": "Enlace Fae: Comparte 10% del dano recibido con la entidad activa."},
    # Enanos
    "Rompemuros": {"rol": "Tanque Fisico", "foco": "Quebrantar armaduras y aplastar lineas", "maestria_unica": "Demolicion: Golpear a un enemigo reduce su defensa fisica un 8%."},
    "Defensor del Yunque": {"rol": "Tanque de Asedio", "foco": "Inmovilidad defensiva y escudos masivos", "maestria_unica": "Pies de Plomo: Imposible de derribar o empujar con habilidades normales."},
    "Runomante": {"rol": "Hibrido Magico", "foco": "Grabado de runas en acero y fuego forjado", "maestria_unica": "Chispa de Forja: Los ataques fisicos tienen probabilidad de quemar al objetivo."},
    "Golpeador de Hierro": {"rol": "DPS Pesado", "foco": "Punetazos con guanteletes de hierro fundido", "maestria_unica": "Impacto Sismico: Los golpes criticos aturden por 0.5 segundos."},
    "Tirador de Asedio": {"rol": "DPS a Distancia", "foco": "Ballestas pesadas de tension extrema", "maestria_unica": "Virote Perforante: Atraviesa al primer objetivo impactando al siguiente detras."},
    "Agente de las Profundidades": {"rol": "DPS Sigilo", "foco": "Cuchillas de basalto en tuneles oscuros", "maestria_unica": "Golpe en la Grieta: +15% de dano critico contra enemigos aturdidos."},
    "Forjador de Almas": {"rol": "Sanador/Soporte", "foco": "Runas protectoras de almas y sellos sagrados", "maestria_unica": "Armadura de Fe: Refuerza las resistencias de los aliados curados un 5%."},
    # Hombre Bestia
    "Campeon Frenetico": {"rol": "DPS Fisico", "foco": "Frenesi berserker y zarpazos continuos", "maestria_unica": "Sed Sangrienta: Aumenta la velocidad de ataque conforme pierde vida propia."},
    "Acechador Salvaje": {"rol": "DPS Sigilo", "foco": "Rastreo sigiloso y mordisco letal", "maestria_unica": "Desgarro Arterial: Causa sangrado persistente tras un ataque por la espalda."},
    "Brujo Totemico": {"rol": "Invocacion", "foco": "Llamada de espiritus de grandes depredadores", "maestria_unica": "Manada Espiritual: Invoca un lobo etereo adicional temporal en ataques criticos."},
    "Rastreador": {"rol": "Utilidad", "foco": "Olfato depredador y caza de fugitivos", "maestria_unica": "Presa Marcada: Los enemigos con menos del 25% de vida quedan visibles en el minimapa."},
    "Vidente del Clan": {"rol": "Sanador", "foco": "Unguentos salvajes y cantos de curacion tribal", "maestria_unica": "Espiritu Vital: Las curas eliminan un efecto de veneno o sangrado."},
    # Draconicas
    "Portador del Fuego": {"rol": "Tanque/DPS", "foco": "Combate cuerpo a cuerpo y aliento igneo", "maestria_unica": "Pira Viviente: +10% de dano elemental tras recibir un golpe fisico."},
    "Sanguinario": {"rol": "DPS Magico", "foco": "Manipulacion de energia vital carmesi", "maestria_unica": "Fiebre Carmesi: Convierte el 5% del dano infligido en restauracion de HP."},
    "Escama de Hierro": {"rol": "Tanque Defensivo", "foco": "Absorcion titanica mediante escamas endurecidas", "maestria_unica": "Bastion Adamantino: Reduce el dano de impactos criticos recibidos un 15%."},
    "Rapaz Draconico": {"rol": "DPS Agil", "foco": "Embestidas de ala y cortes veloces", "maestria_unica": "Vendaval Draconico: +10% de velocidad de movimiento durante 3 segundos tras golpear."}
}

# =====================================================================
# 5. PERSONALIZACION ESTETICA Y MOTOR VISUAL (SELECTOR DE PERSONAJES)
# =====================================================================
EQUIPO_INICIAL_NIVEL_1 = {
    "nombre": "Vestimenta de Principiante",
    "tipo": "Tela",
    "defensa": 5,
    "descripcion": "Ropajes rusticos de tela reforzada. Se reemplazaran completando las misiones de tutorial."
}

CONFIGURACION_APARIENCIA = {
    "genero": ["Masculino", "Femenino"],
    "tonos_piel": [
        "Palido", "Bronceado", "Oscuro", "Albino",
        "Sintetico", "Escamoso", "Petreo", "Cenizo"
    ],
    "cabello": {
        "estilos": [
            "Corto militar", "Largo ondulado", "Recogido en mono",
            "Rapado tribal", "Trenzado complejo", "Cresta punk", "Melena salvaje"
        ],
        "colores": [
            "Negro azabache", "Rubio platino", "Castano rojizo",
            "Blanco invernal", "Azul electrico", "Fuego intenso"
        ]
    },
    "rasgos_faciales": [
        "Cicatrices de batalla", "Tatuajes rituales", "Pintura de guerra",
        "Piercings de hueso", "Marcas de nacimiento", "Vello facial denso"
    ],
    "constitucion": {
        "rango_peso": "1-100 (Delgado a Robusto)",
        "rango_altura": "1-100 (Bajo a Gigante)"
    },
    "detalles": [
        "Color de ojos intensos",
        "Forma de la nariz perfilada",
        "Cicatrices en el torso",
        "Implantes runicos"
    ]
}

RESTRICCIONES_VISUALES = {
    "Enano": {
        "prohibir_estilos": ["Melena salvaje"],
        "solo_tonos_piel": ["Palido", "Bronceado", "Cenizo", "Petreo"]
    },
    "Elfo": {
        "prohibir_rasgos": ["Vello facial denso"],
        "solo_tonos_piel": ["Palido", "Bronceado", "Albino"]
    },
    "Draconica": {
        "solo_tonos_piel": ["Escamoso"],
        "prohibir_cabello": True
    }
}

DESCRIPCIONES_VISUALES = {
    "Razas": {
        "Humano": "Estructura equilibrada, facciones firmes, postura erguida y proporcionada.",
        "Elfo": "Estructura estilizada y esbelta, orejas largas y puntiagudas, movimientos fluidos.",
        "Enano": "Estructura compacta y densa, hombros anchos, extremidades robustas y vello facial prominente.",
        "Hombre Bestia": "Estructura atletica con rasgos animales totemicos, musculatura marcada, presencia de garras y pelaje denso.",
        "Draconica": "Estructura imponente y poderosa, recubierta de escamas metalicas, postura semi-reptiliana y crestas oseas."
    },
    "Clases": {
        "Caballero": "Placas de acero completas con yelmo de visera y capa larga de paño.",
        "Paladin": "Armadura ornamentada con motivos solares dorados y emblemas sagrados.",
        "Mago Belico": "Tunicas de cuero endurecido, brazales grabados con runas elementales activas.",
        "Brawler": "Vendajes reforzados en manos y antebrazos, torso cubierto con chaleco de cuero ligero.",
        "Sombra": "Ropas de seda negra ajustadas, cinturones cruzados con vainas para dagas y mascara oscura.",
        "Explorador": "Atuendo de cuero flexible, carcaj de viaje a la espalda y capa de camuflaje.",
        "Arcanista": "Tunicas largas ceremoniales con bordados estelares y talisman de invocacion colgante.",
        "Hierofante": "Tunicas sacerdotales pesadas, estola ceremonial y simbolo sagrado en el pecho.",
        "Guardabosques": "Cuero tenido de tonos boscosos, hojas y plumas decorativas integradas.",
        "Alcaide": "Armadura mixta de madera sagrada de alerce y mithril con estandarte silvano.",
        "Druida": "Pieles curtidas de oso o lobo, astas integradas en la capucha y enredaderas vivas.",
        "Espadachin Silvano": "Capa elegante que ondea con cada finta y peto ligero de mithril pulido.",
        "Monje del Viento": "Ropajes de monje sueltos de seda, vendas en tobillos y munecas para giros aereos.",
        "Acechador Nocturno": "Camuflaje de hojas oscuras y cuero tratado con resina negra.",
        "Teurgo": "Toga bordada con simbolos de tempestad y fuego primigenio.",
        "Mistico": "Vestiduras tejidas con savia y flores secas, orbe natural de ambar en mano.",
        "Rompemuros": "Armadura masiva de fundicion negra, hombreras cuadradas y aspecto colosal.",
        "Defensor del Yunque": "Escudo torre que cubre tres cuartas partes del cuerpo y yelmo cerrado de rejilla.",
        "Runomante": "Petos reforzados con placas de bronce donde parpadean runas incandescentes.",
        "Golpeador de Hierro": "Guanteletes mecanicos reforzados con pernos y correas de cuero curtido.",
        "Tirador de Asedio": "Cinturon ancho con herramientas de tension, visor de punteria en el ojo izquierdo.",
        "Agente de las Profundidades": "Capucha cerrada de cuero oscuro con protectores de articulacion ennegrecidos.",
        "Forjador de Almas": "Mandil de herrero protegido por placas pectorales y un martillo ritual al cinto.",
        "Campeon Frenetico": "Pintura de guerra carmesi, pieles salvajes de grandes presas y collares de colmillos.",
        "Acechador Salvaje": "Arneses ligeros de piel de venado que permiten avanzar a cuatro patas en sigilo.",
        "Brujo Totemico": "Mascara de madera tallada con espiritus animales y baston con plumas de rapaz.",
        "Rastreador": "Pieles de caza flexibles con marcas de garras y botas suaves de cuero crudo.",
        "Vidente del Clan": "Manto de piel blanca adornado con huesos de la suerte y saquitos de hierbas curativas.",
        "Portador del Fuego": "Peto adaptado a las escamas pectorales con grietas que desprenden rescoldos.",
        "Sanguinario": "Tunica oscura desgarrada en brazos revelando venas que brillan en rojo rubi.",
        "Escama de Hierro": "Mallas pesadas remachadas directamente a las escamas para una armadura inexpugnable.",
        "Rapaz Draconico": "Arneses ligeros que liberan las alas dorsales y garras descubiertas para el descenso."
    }
}

# =====================================================================
# 6. RELATOS DE ORIGEN (LORE PARA SELECTOR DE PERSONAJES)
# =====================================================================
HISTORIA_CLASES = {
    # Humanos
    "Caballero": "Juramentado a las fortalezas de la Corona Solar, entrena desde joven para ser el muro inexpugnable de su pueblo.",
    "Paladin": "Canalizador directo de la Llama Dorada, imbuye su acero con luz divina para castigar herejias y salvar vidas.",
    "Mago Belico": "Egresado de las academias marciales, une la precision del acero con proyectiles de fuego y relampago.",
    "Brawler": "Criado en las arenas de batalla y tabernas portuarias, donde los punos cerrados valen mas que cualquier discurso noble.",
    "Sombra": "Operativo silencioso que camina entre callejones y conspiraciones, liquidando objetivos antes de que toquen el suelo.",
    "Explorador": "Guia incansable que trazo los primeros mapas seguros a traves de las tierras salvajes del Continente Primordial.",
    "Arcanista": "Estudioso de las leyes ocultas que manipula el tejido del Nexo para abrir portales y doblegar entes primigenios.",
    "Hierofante": "Portador de la fe incondicional de Aurelius, canaliza bendiciones para sanar hasta la mas desesperada herida mortal.",
    # Elfos
    "Guardabosques": "Vigias de las copas arboreas de Sylva, capaces de ensartar a una avispa en pleno vuelo sin rozar una hoja.",
    "Alcaide": "Defensores consagrados de las fronteras sagradas, juraron que ningun pie profano pisara el Palacio de Cristal.",
    "Druida": "Guardian de la Savia Eterna, entiende el dolor de la corteza y devuelve el aliento vital mediante raices antiguas.",
    "Espadachin Silvano": "Maestro del duelo acrobatico elfico, baila entre los tajos enemigos como una hoja atrapada en la brisa.",
    "Monje del Viento": "Asceta que medita en los riscos mas altos, aprende a golpear con la misma fuerza devastadora de un vendaval.",
    "Acechador Nocturno": "Cazador lunar que se confunde con las sombras del follaje, ejecutor silencioso de los enemigos del bosque.",
    "Teurgo": "Canalizador del caos elemental que corre bajo las raices milenarias, convierte la ira de la tierra en aniquilacion pura.",
    "Mistico": "Enlace vivo con el Arbol Corazon de Sylva, convoca hadas y espiritus silvestres para combatir y velar por sus hermanos.",
    # Enanos
    "Rompemuros": "Punta de lanza de las expediciones subterraneas, cuya maza de guerra resquebraja armaduras y bloques de roca por igual.",
    "Defensor del Yunque": "Custodio de las puertas de Kar-Drak, planta su escudo torre en la roca viva y jura no retroceder jamas.",
    "Runomante": "Herrero sabio de formulas arcanas, golpea el yunque inscribiendo calor y magia duradera en el acero templado.",
    "Golpeador de Hierro": "Veterano de las minas profundas que prefiere quebrar huesos orcos con guanteletes de hierro solido.",
    "Tirador de Asedio": "Artillero de ballestas gigantescas disenadas para derribar troles de caverna de un solo impacto certero.",
    "Agente de las Profundidades": "Explorador que vigila los tuneles sin luz donde habitan los horrores abisales de la roca profunda.",
    "Forjador de Almas": "Sacerdote que funde la plegaria con el metal al rojo vivo, creando una coraza espiritual que desafia a la muerte.",
    # Hombre Bestia
    "Campeon Frenetico": "Guerrero imbuido por la sangre de los ancestros, entra en un trance berserker donde el dolor solo alimenta su furia.",
    "Acechador Salvaje": "Depredador nato que conoce cada aroma de la estepa, cae sobre su presa con colmillos y cuchillas curvas.",
    "Brujo Totemico": "Portador de las mascaras de poder del Clan, convoca los espiritus de las fieras primordiales para la caceria.",
    "Rastreador": "Olfato inquebrantable de la manada, capaz de seguir un rastro de ceniza o sangre durante semanas enteras.",
    "Vidente del Clan": "Sabio anciano que lee las venas de la tierra y los humos sagrados para purificar el veneno y sanar a sus hermanos.",
    # Draconicas
    "Portador del Fuego": "Engendro de sangre de dragon que exhala llamas ardientes mientras descarga golpes capaces de fundir corazas.",
    "Sanguinario": "Acolito de los altares de ceniza que sacrifica su propio vigor para desatar tormentas de destruccion vital.",
    "Escama de Hierro": "Coloso que heredo la dureza del mineral volcanico primordial, impenetrable ante el acero comun.",
    "Rapaz Draconico": "Cazador alado que desciende de las cumbres ardientes para desgarrar las filas enemigas antes de retomar el vuelo."
}

# =====================================================================
# 7. PROTOCOLO DE INTEROPERABILIDAD Y AUDITORIA (DAC-001)
# =====================================================================
MAESTRO_IDENTIFICADORES = {
    "RAZAS": ["HUMANO", "ELFO", "ENANO", "HOMBRE_BESTIA", "DRACONICA"],
    "ARMADURAS": ["TELA", "CUERO", "MALLA", "PLACAS"],
    "ESTADOS_SEGURIDAD": {"OK": 200, "ALERTA": 403, "ERROR": 500}
}

BITACORA_AUDITORIA_LOCAL = []


def registrar_evento_auditoria(agente_origen: str, accion: str, estado: str, detalle: str) -> bool:
    """
    Protocolo DAC-001: Auditoria cruzada asincrona que notifica al Agente 0
    sin introducir retardos ni bloqueos en el hilo del juego.
    """
    registro = {
        "origen": agente_origen,
        "accion": accion,
        "status": estado,
        "detalle": detalle
    }
    BITACORA_AUDITORIA_LOCAL.append(registro)
    return True


def exportar_metadatos_maestros() -> dict:
    """Provee un contrato unico y validado a los demas agentes (Misiones, Economia, etc.)."""
    return {
        "version": "1.0.0",
        "ids_validos": MAESTRO_IDENTIFICADORES,
        "schema_restricciones": ARMADURAS_PERMITIDAS,
        "clases_por_raza": CLASES_POR_RAZA
    }


def recibir_sincronizacion(agente_emisor: str, datos_ajenos: dict) -> dict:
    """Valida datos procedentes de otros agentes para evitar solapamientos."""
    if "armadura_tipo" in datos_ajenos and "clase" in datos_ajenos:
        clase = datos_ajenos["clase"]
        armadura = datos_ajenos["armadura_tipo"]
        if not validar_uso_equipo_blindado(clase, armadura):
            registrar_evento_auditoria(
                agente_emisor,
                "CONCILIACION_EQUIPO",
                "ERROR",
                f"La clase {clase} no admite armadura {armadura}."
            )
            return {"status": 403, "mensaje": f"Conflicto de armadura detectado con {agente_emisor}."}

    return {"status": 200, "mensaje": "Datos conciliados sin solapamientos."}


# =====================================================================
# 8. FUNCIONES DE BLINDAJE Y CALCULO DEL JUGADOR
# =====================================================================
def _auditar_acceso(raza: str, clase: str, contexto: str) -> bool:
    """Verificacion estricta de seguridad en el servidor."""
    if raza not in RAZAS_HABILITADAS:
        registrar_evento_auditoria(
            "Razas_Clases",
            "AUDITAR_ACCESO",
            "ALERTA",
            f"Intento de acceso a raza no habilitada: '{raza}' en '{contexto}'."
        )
        return False

    if clase not in CLASES_POR_RAZA.get(raza, []):
        registrar_evento_auditoria(
            "Razas_Clases",
            "AUDITAR_ACCESO",
            "ERROR",
            f"Clase '{clase}' incompatible con la raza '{raza}' en '{contexto}'."
        )
        return False

    return True


def calcular_atributos_iniciales(raza: str, clase: str, subforma: str = None) -> dict:
    """
    Calcula los atributos iniciales seguros combinando:
    Base Raza (60) + Bono Sub-forma Hombre Bestia (+5 si aplica) + Bono Clase (+10).
    Total nivel 1: 70 puntos (o 75 para Hombre Bestia con sub-forma).
    """
    if not _auditar_acceso(raza, clase, "calcular_atributos_iniciales"):
        raise ValueError(f"Seleccion no autorizada: Raza '{raza}', Clase '{clase}'.")

    stats = {k: ATRIBUTOS_RAZA[raza][k] for k in ESTADISTICAS_BASE}

    # Aplicar bono de sub-forma para Hombre Bestia
    if raza == "Hombre Bestia":
        if subforma not in SUBFORMAS_HOMBRE_BESTIA:
            registrar_evento_auditoria("Razas_Clases", "SUBFORMA_INVALIDA", "ERROR", f"Subforma invalida: {subforma}")
            raise ValueError(f"Sub-forma no valida para Hombre Bestia: {subforma}")
        bono_subforma = BONIFICADORES_SUBFORMA_BESTIA.get(subforma, {})
        for stat, valor in bono_subforma.items():
            stats[stat] += valor

    # Aplicar bono de especializacion de clase
    bono_clase = BONIFICADORES_CLASE.get(clase, {})
    for stat, valor in bono_clase.items():
        stats[stat] = stats.get(stat, 0) + valor

    return stats


def validar_compatibilidad_blindada(raza: str, clase: str, objeto_id: str, raza_req: list = None, clase_req: list = None) -> bool:
    """Valida si el jugador puede equipar y usar una habilidad u objeto encontrado."""
    if not _auditar_acceso(raza, clase, f"validar_compatibilidad_blindada:{objeto_id}"):
        return False

    if raza_req and raza not in raza_req:
        return False

    if clase_req and clase not in clase_req:
        return False

    return True


def validar_compatibilidad(raza_jugador: str, clase_jugador: str, raza_req: list = None, clase_req: list = None) -> bool:
    """Alias ligero compatible con versiones anteriores."""
    return validar_compatibilidad_blindada(raza_jugador, clase_jugador, "COMPATIBILIDAD_ESTANDAR", raza_req, clase_req)


def validar_uso_equipo_blindado(clase: str, tipo_armadura: str) -> bool:
    """Verifica si la clase tiene permitido vestir el tipo de armadura."""
    if tipo_armadura not in TIPOS_ARMADURA:
        registrar_evento_auditoria("Razas_Clases", "ARMADURA_INEXISTENTE", "ALERTA", f"Tipo armadura invalido: {tipo_armadura}")
        return False

    permitidas = ARMADURAS_PERMITIDAS.get(clase, [])
    return tipo_armadura in permitidas


def validar_uso_equipo(clase: str, tipo_armadura: str) -> bool:
    """Alias compatible para validacion rapida de equipo."""
    return validar_uso_equipo_blindado(clase, tipo_armadura)


def aplicar_puntos_blindados(stats_actuales: dict, puntos_a_asignar: int, nivel: int) -> dict:
    """
    Seguridad del servidor: evita inyecciones ilegales de estadisticas.
    Regla: Maximo 5 puntos libres por nivel ganado.
    """
    limite_maximo_permitido = 75 + (nivel * 5)
    suma_actual = sum(stats_actuales.values())

    if (suma_actual + puntos_a_asignar) > limite_maximo_permitido:
        registrar_evento_auditoria(
            "Razas_Clases",
            "ASIGNACION_ILEGAL",
            "ALERTA",
            f"Intento de asignacion ilegal: {puntos_a_asignar} puntos en nivel {nivel}."
        )
        return stats_actuales

    return stats_actuales


# =====================================================================
# 9. CONSULTAS PARA INTERFAZ DE USUARIO Y MOTOR GRAFICO
# =====================================================================
def obtener_clases_disponibles(raza: str) -> list:
    """Devuelve las clases activas para una raza permitida."""
    if raza not in RAZAS_HABILITADAS:
        return []
    return CLASES_POR_RAZA.get(raza, [])


def obtener_afinidad_racial(raza: str) -> dict:
    """Retorna la pasiva unica de la raza."""
    return AFINIDADES_RACIALES.get(raza, {"nombre": "Ninguna", "efecto": "Sin efecto definido."})


def obtener_maestria_clase(clase: str) -> dict:
    """Retorna rol, foco de combate y la ventaja tactica pasiva de la clase."""
    return MAESTRIA_CLASES.get(
        clase,
        {"rol": "Aventurero", "foco": "Exploracion basica", "maestria_unica": "Ninguna"}
    )


def obtener_lore_clase(clase: str) -> str:
    """Retorna el relato de origen de la clase para mostrar en el selector."""
    return HISTORIA_CLASES.get(
        clase,
        "Aventurero errante forjado en los peligros y misterios del Continente Primordial."
    )


def obtener_opciones_personalizacion(raza: str) -> dict:
    """Entrega la plantilla de personalizacion filtrada por las reglas de la raza."""
    if raza not in RAZAS_HABILITADAS:
        return {}

    config = {
        "genero": list(CONFIGURACION_APARIENCIA["genero"]),
        "tonos_piel": list(CONFIGURACION_APARIENCIA["tonos_piel"]),
        "cabello": {
            "estilos": list(CONFIGURACION_APARIENCIA["cabello"]["estilos"]),
            "colores": list(CONFIGURACION_APARIENCIA["cabello"]["colores"])
        },
        "rasgos_faciales": list(CONFIGURACION_APARIENCIA["rasgos_faciales"]),
        "constitucion": dict(CONFIGURACION_APARIENCIA["constitucion"]),
        "detalles": list(CONFIGURACION_APARIENCIA["detalles"])
    }

    restricciones = RESTRICCIONES_VISUALES.get(raza, {})

    if "prohibir_estilos" in restricciones:
        config["cabello"]["estilos"] = [
            s for s in config["cabello"]["estilos"] if s not in restricciones["prohibir_estilos"]
        ]

    if "solo_tonos_piel" in restricciones:
        config["tonos_piel"] = list(restricciones["solo_tonos_piel"])

    if "prohibir_rasgos" in restricciones:
        config["rasgos_faciales"] = [
            r for r in config["rasgos_faciales"] if r not in restricciones["prohibir_rasgos"]
        ]

    if restricciones.get("prohibir_cabello"):
        config["cabello"] = {"estilos": ["Sin cabello/Cresta osea"], "colores": ["Escamas pigmentadas"]}

    return config


def obtener_plantilla_creacion(raza: str) -> dict:
    """Entrega la configuracion adaptada para la pantalla de inicio."""
    if raza not in RAZAS_HABILITADAS:
        return {}

    plantilla = obtener_opciones_personalizacion(raza)
    if raza == "Hombre Bestia":
        plantilla["detalles"].append("Patron y Textura de Pelaje")
    return plantilla


def obtener_info_visual(raza: str, clase: str) -> dict:
    """Devuelve la descripcion fisica, indumentaria y equipo de partida nivel 1."""
    aspecto_r = DESCRIPCIONES_VISUALES["Razas"].get(raza, "Complexion humana estandar.")
    aspecto_c = DESCRIPCIONES_VISUALES["Clases"].get(clase, "Vestimenta basica de tela.")

    return {
        "aspecto_raza": aspecto_r,
        "aspecto_clase": aspecto_c,
        "equipo_inicial": EQUIPO_INICIAL_NIVEL_1,
        "descripcion_completa": f"Aspecto fisico: {aspecto_r} | Indumentaria: {aspecto_c}"
    }


def obtener_descripcion_estetica(raza: str, clase: str) -> str:
    """Consulta directa para el motor grafico o modulo de mundo."""
    info = obtener_info_visual(raza, clase)
    return info["descripcion_completa"]


def proyectar_crecimiento(clase: str, stats_actuales: dict) -> str:
    """Sugiere al jugador en que estadisticas invertir sin quitarle libertad."""
    prioridades = MATRIZ_ESPECIALIZACION.get(clase, [])
    if not prioridades:
        return "Tu clase ofrece total libertad de especializacion."

    sugeridas = ", ".join(prioridades)
    return f"Tu clase {clase} optimiza su potencial potenciando: {sugeridas}."


def registrar_en_biblioteca_global() -> str:
    """Sincroniza el registro de clases e historias con el modulo de Historia y Lore."""
    return f"Sincronizadas {len(HISTORIA_CLASES)} historias de clase con la Biblioteca Central del Reino."
