from utils import recibirLetras;

# ================================================================
# SISTEMA EXPERTO: Diagnóstico de PC
# Implementación con motor de inferencia hacia adelante
# ================================================================

# ──────────────────────────────────────────────────────────────
# COMPONENTE 1: BASE DE CONOCIMIENTO
# Aquí vive el conocimiento del experto técnico.
# Cada regla tiene: id, condiciones (lista de síntomas requeridos),
# conclusión y un factor de confianza de 0 a 1.
# ──────────────────────────────────────────────────────────────

base_de_conocimiento = [
    {
        "id": "R01",
        "descripcion": "Fuente de poder dañada",
        "condiciones": ["no_enciende", "sin_luces", "sin_sonido"],
        "conclusion": "Revisar o reemplazar la fuente de poder",
        "confianza": 0.92
    },
    {
        "id": "R02",
        "descripcion": "Falla de RAM",
        "condiciones": ["enciende", "pitidos_arranque", "sin_video"],
        "conclusion": "Probar con módulos de RAM de a uno",
        "confianza": 0.88
    },
    {
        "id": "R03",
        "descripcion": "Falla de tarjeta de video",
        "condiciones": ["enciende", "pantalla_negra", "sin_pitidos"],
        "conclusion": "Revisar tarjeta de video y conexiones del monitor",
        "confianza": 0.80
    },
    {
        "id": "R04",
        "descripcion": "Problemas de almacenamiento",
        "condiciones": ["enciende", "inicia_lento", "disco_al_100"],
        "conclusion": "Verificar salud del disco duro con herramienta SMART",
        "confianza": 0.85
    },
    {
        "id": "R05",
        "descripcion": "Infección por malware",
        "condiciones": ["enciende", "inicia_lento", "ventilador_siempre_activo"],
        "conclusion": "Escanear con antivirus y revisar procesos en segundo plano",
        "confianza": 0.72
    },
    {
        "id": "R06",
        "descripcion": "Driver o RAM dañada",
        "condiciones": ["enciende", "pantalla_azul_frecuente"],
        "conclusion": "Actualizar drivers y testear memoria RAM con MemTest86",
        "confianza": 0.87
    },
    {
        "id": "R07",
        "descripcion": "Sobrecalentamiento",
        "condiciones": ["enciende", "se_apaga_solo", "calor_excesivo"],
        "conclusion": "Limpiar ventiladores y reaplicar pasta térmica",
        "confianza": 0.90
    },
    {
        "id": "R08",
        "descripcion": "Problema de BIOS",
        "condiciones": ["enciende", "pantalla_negra", "sin_pitidos", "se_apaga_solo", "cambios_bios_recientes"],
        "conclusion": "Retirar la batería o aplicar la restauración forzada de firmware mediante USB BIOS Flashback",
        "confianza": 0.83
    },
    {
        "id": "R09",
        "descripcion": "Problema de placa madre",
        "condiciones": ["enciende", "pantalla_negra", "sin_pitidos", "olor_quemado_placa"],
        "conclusion": "Revisar placa base y conexiones internas",
        "confianza": 0.82
    },
    {
        "id": "R10",
        "descripcion": "Falla de hardware de audio",
        "condiciones": ["enciende", "sin_audio", "audio_no_detectado"],
        "conclusion": "Revisar conexión de la tarjeta de sonido, probar con auriculares/parlantes distintos y verificar en el administrador de dispositivos",
        "confianza": 0.90
    }
]



# ──────────────────────────────────────────────────────────────
# COMPONENTE 2: BASE DE HECHOS (Working Memory)
# Estado actual del caso. Usamos un set de Python para
# representar los síntomas presentes (eficiente para búsqueda).
# ──────────────────────────────────────────────────────────────

base_de_hechos = set()  # vacía al inicio, se llena con los síntomas

# ──────────────────────────────────────────────────────────────
# COMPONENTE 3: MOTOR DE INFERENCIA
# Funciones de equiparación y resolución de conflictos
# ──────────────────────────────────────────────────────────────

def equiparar(base_conocimiento, hechos):
    """
    Proceso de equiparación (pattern matching).
    Retorna todas las reglas cuyas condiciones están satisfechas
    por los hechos actuales. Esto es el 'conflict set'.
    """
    conflict_set = []
    for regla in base_conocimiento:
        # Verificar si TODOS los síntomas de la regla están en los hechos
        # set.issubset() es O(len(condiciones)), más eficiente que un bucle
        if set(regla['condiciones']).issubset(hechos):
            conflict_set.append(regla)

    return conflict_set


def resolver_conflictos(conflict_set):
    """
    Estrategia de resolución de conflictos: mayor confianza.
    Si hay empate, preferir la regla con más condiciones (más específica).
    """
    if not conflict_set:
        return None
    return sorted(
        conflict_set,
        key=lambda r: (r['confianza'], len(r['condiciones'])),reverse=True
    )


def inferir(base_conocimiento, hechos):
    """
    Motor de inferencia principal.
    Ejecuta el ciclo de equiparación → resolución → ejecución.
    """
    print()
    print('━' * 55)
    print('  MOTOR DE INFERENCIA INICIADO')
    print('━' * 55)
    print(f'  Hechos ingresados: {hechos}')
    print()

    conflict_set = equiparar(base_conocimiento, hechos)

    if not conflict_set:
        print('  ⚠ No se encontraron reglas aplicables.')
        print('  Considera agregar más síntomas o revisar la base de conocimiento.')
        return

    print(f'  Reglas que aplican (conflict set): {[r["id"] for r in conflict_set]}')
    print()

    reglas = resolver_conflictos(conflict_set)

    print('  DIAGNÓSTICO')
    print('  ───────────────────────────────────────────────────')
    contador = 1;
    for regla in reglas:
        print(f'  -> Diagnostico No.{contador}')
        print(f'  Regla aplicada: {regla["id"]} — {regla["descripcion"]}')
        print(f'  Recomendación:  {regla["conclusion"]}')
        print(f'  Confianza:      {regla["confianza"] * 100:.0f}%')
        contador += 1;
        print()

    regla = reglas[0]

    # COMPONENTE 4: INTERFAZ DE EXPLICACIÓN
    print('  TRAZABILIDAD DEL RAZONAMIENTO')
    print('  ───────────────────────────────────────────────────')
    print(f'  Síntomas que activaron la regla: {regla["condiciones"]}')
    if len(conflict_set) > 1:
        descartadas = [r['id'] for r in conflict_set if r['id'] != regla['id']]
        print(f'  Reglas descartadas por menor confianza: {descartadas}')
    
    mostrar_backward_chaining(base_conocimiento, hechos, regla)
    print('━' * 55)


# ──────────────────────────────────────────────────────────────
# COMPONENTE 3b: ENCADENAMIENTO HACIA ATRAS (BAKCWARD CHAIN)
# Toma todas la hipotesis, las busca y las compara con las 
# condiciones, para dar solo una sola hipotesis
# ──────────────────────────────────────────────────────────────
def buscar_regla(meta, base_conocimiento):
    return next(  # Extrae la primera regla encontrada
        (r for r in base_conocimiento
         if r['id'] == meta or r['descripcion'] == meta or r['conclusion'] == meta),
        None
    )


def backward_chain(meta, base_conocimiento, hechos):
    """
    Encadenamiento hacia atrás.
    Dada una meta (id, descripcion o conclusion de una regla), determina
    de forma recursiva que sintomas faltan por confirmar en 'hechos'
    para llegar a esa conclusion.
    """
    visitados = set()

    def resolver(meta):
        regla = buscar_regla(meta, base_conocimiento)

        if regla is None:
            return [] if meta in hechos else [meta]

        if regla['id'] in visitados:
            return []
        visitados.add(regla['id'])

        faltantes = []
        for condicion in regla['condiciones']:
            if condicion in hechos:
                continue

            sub_regla = buscar_regla(condicion, base_conocimiento)
            if sub_regla:
                faltantes.extend(resolver(condicion))
            else:
                faltantes.append(condicion)

        return faltantes

    return resolver(meta)


def mostrar_backward_chaining(base_conocimiento, hechos, regla_confirmada):
    print()
    print('  ENCADENAMIENTO HACIA ATRAS (verificacion del diagnostico)')
    print('  ───────────────────────────────────────────────────')

    faltantes = backward_chain(regla_confirmada['id'], base_conocimiento, hechos)

    if not faltantes:
        print(f'  Diagnostico confirmado: {regla_confirmada["id"]} — {regla_confirmada["descripcion"]}')
        print(f'  Todos los sintomas necesarios estan presentes: {regla_confirmada["condiciones"]}')
        print()
    else:
        print(f'  Diagnostico "{regla_confirmada["descripcion"]}" aun incompleto.')
        print(f'  Faltaria confirmar: {faltantes}')
        print()

# ──────────────────────────────────────────────────────────────
# COMPONENTE 5: INTERFAZ DE USUARIO
# ──────────────────────────────────────────────────────────────

PREGUNTAS = {
    "no_enciende":              "¿El equipo NO enciende (sin luces, sin sonido)?",
    "sin_luces":                "¿No hay ninguna luz LED encendida?",
    "sin_sonido":               "¿No se escucha ningún sonido al encender?",
    "enciende":                 "¿El equipo SÍ enciende (hay luces y/o sonido)?",
    "pitidos_arranque":         "¿Se escuchan pitidos (beeps) al encender?",
    "sin_video":                "¿La pantalla no muestra absolutamente nada?",
    "pantalla_negra":           "¿La pantalla queda en negro (sin pitidos)?",
    "sin_pitidos":              "¿No se escuchan pitidos?",
    "inicia_lento":             "¿El equipo tarda más de 3 minutos en iniciar?",
    "disco_al_100":             "¿El administrador de tareas muestra disco al 100%?",
    "ventilador_siempre_activo":"¿El ventilador está siempre a máxima velocidad?",
    "pantalla_azul_frecuente":  "¿Aparece pantalla azul (BSOD) con frecuencia?",
    "se_apaga_solo":            "¿El equipo se apaga solo sin advertencia?",
    "calor_excesivo":           "¿El chasis está muy caliente al tacto?", 
    # Se agregaron nuevas preguntas para tener consistencia ccn la base de conocimeinto
    "cambios_bios_recientes":    "¿Se actualizo o se realizaron cambios recientes en la BIOS/UEFI?",
    "olor_quemado_placa":        "¿Percibes olor a quemado o ves componentes (capacitores) hinchados/dañados en la placa madre?",
    "sin_audio":                "¿El equipo no emite ningún sonido por los parlantes o auriculares?",
    "audio_no_detectado":       "¿El sistema no detecta ningún dispositivo de audio conectado?"
}

def consultar():
    print()
    print('=' * 55)
    print('  SISTEMA EXPERTO: Diagnóstico de Computador')
    print('  Responde s (sí) o n (no) a cada pregunta')
    print('=' * 55)
    print()

    for sintoma, pregunta in PREGUNTAS.items():
        pregu = input(f'  {pregunta} [s/n]: ').strip().lower();
        resp = recibirLetras(pregu)
        if resp == 's':
            base_de_hechos.add(sintoma)
    inferir(base_de_conocimiento, base_de_hechos)


# Ejecutar
consultar()
