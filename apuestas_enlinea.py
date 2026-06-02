from faker import Faker
import random
import pandas as pd
from sqlalchemy import create_engine
from datetime import timedelta

# -------------------------
# CONFIG
# -------------------------
fake = Faker("es_CO")


engine = create_engine(
    "mysql+pymysql://root:root@localhost:3306/apuestas_enlinea"
)

CIUDADES = {

    "Colombia": [
        "Bogotá", "Medellín", "Cali", "Barranquilla",
        "Cartagena", "Bucaramanga", "Pereira", "Manizales",
        "Cúcuta", "Santa Marta", "Ibagué", "Villavicencio",
        "Pasto", "Montería", "Neiva", "Armenia"
    ],

    "México": [
        "Ciudad de México", "Monterrey", "Guadalajara",
        "Puebla", "Tijuana", "León", "Querétaro",
        "Mérida", "Cancún", "Toluca", "Chihuahua",
        "San Luis Potosí", "Aguascalientes", "Hermosillo"
    ],

    "Argentina": [
        "Buenos Aires", "Córdoba", "Rosario",
        "Mendoza", "La Plata", "Mar del Plata",
        "San Miguel de Tucumán", "Salta", "Neuquén",
        "Santa Fe", "Corrientes"
    ],

    "Chile": [
        "Santiago", "Valparaíso", "Concepción",
        "La Serena", "Antofagasta", "Temuco",
        "Iquique", "Puerto Montt", "Viña del Mar"
    ],

    "Brasil": [
        "São Paulo", "Rio de Janeiro", "Brasilia",
        "Salvador", "Fortaleza", "Belo Horizonte",
        "Curitiba", "Recife", "Manaus",
        "Porto Alegre", "Florianópolis"
    ],

    "Perú": [
        "Lima", "Cusco", "Arequipa",
        "Trujillo", "Piura", "Chiclayo",
        "Iquitos", "Tacna", "Huancayo"
    ],

    "Uruguay": [
        "Montevideo", "Punta del Este",
        "Salto", "Paysandú", "Maldonado"
    ],

    "Paraguay": [
        "Asunción", "Ciudad del Este",
        "Encarnación", "San Lorenzo", "Luque"
    ],

    "Bolivia": [
        "La Paz", "Santa Cruz",
        "Cochabamba", "Sucre", "Oruro",
        "Tarija"
    ],

    "Ecuador": [
        "Quito", "Guayaquil", "Cuenca",
        "Manta", "Ambato", "Loja"
    ],

    "Venezuela": [
        "Caracas", "Maracaibo", "Valencia",
        "Barquisimeto", "Mérida", "San Cristóbal"
    ],

    "Costa Rica": [
        "San José", "Alajuela",
        "Cartago", "Heredia", "Limón"
    ],

    "Panamá": [
        "Ciudad de Panamá", "Colón",
        "David", "Santiago", "Chitré"
    ],

    "Guatemala": [
        "Ciudad de Guatemala", "Antigua Guatemala",
        "Quetzaltenango", "Escuintla"
    ],

    "Honduras": [
        "Tegucigalpa", "San Pedro Sula",
        "La Ceiba", "Choluteca"
    ],

    "El Salvador": [
        "San Salvador", "Santa Ana",
        "San Miguel", "Soyapango"
    ],

    "Nicaragua": [
        "Managua", "León",
        "Granada", "Masaya"
    ],

    "República Dominicana": [
        "Santo Domingo", "Santiago de los Caballeros",
        "La Romana", "San Pedro de Macorís"
    ],

    "Puerto Rico": [
        "San Juan", "Ponce",
        "Mayagüez", "Caguas"
    ],

    "España": [
        "Madrid", "Barcelona", "Valencia",
        "Sevilla", "Bilbao", "Málaga",
        "Zaragoza", "Alicante"
    ]
}

PAISES = list(CIUDADES.keys())

ESTADOS_USUARIO = ["activo","suspendido","bloqueado"]

TIPOS_POR_DEPORTE = {
    "Fútbol": "equipo",
    "Basketball": "equipo",
    "Baseball": "equipo",
    "Tennis": "jugador"
}

MERCADOS_POR_DEPORTE = {
    "Fútbol": ["ganador","goles","ambos_marcan"],
    "Basketball": ["ganador","puntos_totales"],
    "Tennis": ["ganador","sets"],
    "Baseball": ["ganador","carreras"]
}

EQUIPOS = [
    "Real Madrid","Barcelona","Manchester City","PSG",
    "Lakers","Celtics","Yankees","Dodgers",
    "Atlético Nacional","Millonarios","Deportivo Pereira","Tolima"
]


# =========================================================
# RESULTADOS
# =========================================================
def generar_resultado(deporte):
    if deporte == "Fútbol":
        return f"{random.randint(0,5)}-{random.randint(0,5)}"
    elif deporte == "Basketball":
        return f"{random.randint(70,130)}-{random.randint(70,130)}"
    elif deporte == "Tennis":
        return random.choice(["2-0","2-1","3-0","3-1","3-2"])
    elif deporte == "Baseball":
        return f"{random.randint(1,15)}-{random.randint(1,15)}"
    return "0-0"

# =========================================================
# 1. USUARIO
# =========================================================
def generar_usuario(n=1000):
    data = []
    for i in range(n):
         pais = random.choice(PAISES)
         ciudad = random.choice(CIUDADES[pais])
         data.append({
            "id_usuario": i + 1,
            "documento_identidad": fake.unique.random_number(digits=10),
            "nombre": fake.first_name(),
            "apellido": fake.last_name(),
            "telefono": fake.msisdn()[:20],
            "email": fake.unique.email(),
            "contrasenia": fake.password(),
            "direccion": fake.street_address(),
            "ciudad": ciudad,
            "pais": pais,
            "fecha_registro": fake.date_time_between("-3y","now"),
            "estado": random.choice(ESTADOS_USUARIO),
            "perfil": random.choices(
                ["casual","medio","vip"],
                weights=[70,25,5]
            )[0]
        })
    return pd.DataFrame(data)

# =========================================================
# 2. CUENTA
# =========================================================
def generar_cuenta(df):
    return pd.DataFrame([
        {
            "id_cuenta": i+1,
            "saldo_actual": round(random.uniform(10000,1000000),2),
            "usuario_id_usuario": r["id_usuario"]
        }
        for i,r in df.iterrows()
    ])

# =========================================================
# 3. METODO PAGO
# =========================================================
def generar_metodo_pago(df):
    data=[]
    idm=1

    for _,u in df.iterrows():
        for _ in range(random.randint(1,3)):
            data.append({
                "id_metodo": idm,
                "tipo_metodo_pago": random.choices(
                    ["tarjeta","transferencia","billetera"],
                    [60,25,15]
                )[0],
                "proveedor": fake.company(),
                "fecha_expiracion": fake.date_between("+1y","+5y"),
                "estado": random.choice(["activo","inactivo"]),
                "usuario_id_usuario": u["id_usuario"]
            })
            idm+=1
    return pd.DataFrame(data)

# =========================================================
# 4. TRANSACCION
# =========================================================
def generar_transaccion(usuarios, metodos):
    data=[]
    for i in range(len(usuarios)*2):
        data.append({
            "id_transaccion": i+1,
            "tipo_transaccion": random.choice(
                ["deposito","retiro","ajuste","apuesta","premio","bono"]
            ),
            "estado": random.choice(["pendiente","aprobado","rechazado"]),
            "monto": round(random.uniform(1000,500000),2),
            "fecha_hora": fake.date_time_between("-3y","now"),
            "referencia_externa": fake.uuid4(),
            "usuario_id_usuario": random.choice(usuarios["id_usuario"].tolist()),
            "metodo_pago_id_metodo": random.choice(metodos["id_metodo"].tolist())
        })
    return pd.DataFrame(data)

# =========================================================
# 5. TICKET
# =========================================================
def generar_ticket(usuarios):
    data=[]
    idt=1

    for _,u in usuarios.iterrows():
        perfil=u["perfil"]

        n = random.randint(1,5) if perfil=="casual" else \
            random.randint(10,30) if perfil=="medio" else \
            random.randint(30,100)

        for _ in range(n):
            data.append({
                "id_ticket": idt,
                "tipo_ticket": random.choices(
                    ["simple","combinada","sistema"],
                    [50,35,15]
                )[0],
                "fecha_hora": fake.date_time_between("-3y","now"),

                "monto_total": 0.0,
                "cuota_total": 1.0,
                "ganancia_estimada": 0.0,

                "estado_ticket": random.choices(
                    ["pendiente","ganado","perdido","parcial","anulado"],
                    [10,25,55,5,5]
                )[0],
                "usuario_id_usuario": u["id_usuario"]
            })
            idt+=1

    return pd.DataFrame(data)

# =========================================================
# 6. LIGA
# =========================================================
def generar_liga(n=100):
    return pd.DataFrame([
        {
            "id_liga": i+1,
            "nombre": fake.word().capitalize()+" League",
            "pais": random.choice(PAISES)
        }
        for i in range(n)
    ])

# =========================================================
# 7. EVENTO
# =========================================================
def generar_evento(ligas):
    data=[]
    ide=1

    for _,l in ligas.iterrows():
        for _ in range(random.randint(5,30)):

            deporte=random.choice(list(MERCADOS_POR_DEPORTE.keys()))
            estado=random.choices(
                ["pendiente","finalizado","cancelado"],
                [20,75,5]
            )[0]

            data.append({
                "id_evento": ide,
                "deporte": deporte,
                "fecha_hora": fake.date_time_between("-3y","now"),
                "estado": estado,
                "resultado_final": generar_resultado(deporte) if estado=="finalizado" else None,
                "liga_id_liga": l["id_liga"]
            })

            ide+=1

    return pd.DataFrame(data)

# =========================================================
# 8. MERCADO
# =========================================================
def generar_mercado(evento_df):
    data=[]
    idm=1

    for _,e in evento_df.iterrows():
        for m in MERCADOS_POR_DEPORTE[e["deporte"]]:
            data.append({
                "id_mercado": idm,
                "tipo": m,
                "descripcion": f"Mercado de {m}",
                "estado": random.choice(["activo","cerrado","cancelado"]),
                "evento_id_evento": e["id_evento"]
            })
            idm+=1

    return pd.DataFrame(data)

# =========================================================
# 9. OPCION MERCADO
# =========================================================
def generar_opcion_mercado(mercado_df):
    data=[]

    for _,r in mercado_df.iterrows():

        if r["tipo"]=="ganador":
            opciones=["Local","Visitante"]
        elif r["tipo"]=="goles":
            opciones=["Más de 2.5","Menos de 2.5"]
        else:
            opciones=["Sí","No"]

        for op in opciones:
            data.append({
                "id_opcion_mercado": len(data)+1,
                "nombre": op,
                "mercado_id_mercado": r["id_mercado"]
            })

    return pd.DataFrame(data)

# =========================================================
# 10. HISTORIAL
# =========================================================
def generar_historial(opcion_df):
    data=[]
    idh=1

    for _,o in opcion_df.iterrows():
        for _ in range(random.randint(5,20)):
            inicio=fake.date_time_between("-3y","now")

            data.append({
                "id_historial_cuotas": idh,
                "probabilidad": round(random.uniform(0.25,0.85),4),
                "cuota": round(random.uniform(1.2,6.5),2),
                "fecha_hora_inicio": inicio,
                "fecha_hora_fin": inicio + timedelta(minutes=random.randint(5,500)),
                "id_opcion_mercado": o["id_opcion_mercado"]
            })
            idh+=1

    return pd.DataFrame(data)

# =========================================================
# 11. PARTICIPANTE
# =========================================================
def generar_participante(n=500):
    data=[]

    for i,eq in enumerate(EQUIPOS):
        data.append({
            "id_participante": i+1,
            "nombre": eq,
            "tipo": "equipo",
            "pais": random.choice(PAISES)
        })

    base=len(EQUIPOS)

    for i in range(n):
        data.append({
            "id_participante": base+i+1,
            "nombre": fake.name(),
            "tipo": "jugador",
            "pais": random.choice(PAISES)
        })

    return pd.DataFrame(data)

# =========================================================
# 12. EVENTO_PARTICIPANTE
# =========================================================
def generar_evento_participante(evento_df, participante_df):
    data=[]

    for _,e in evento_df.iterrows():
        tipo=TIPOS_POR_DEPORTE[e["deporte"]]

        validos=participante_df[participante_df["tipo"]==tipo]

        if len(validos)<2:
            continue

        seleccion=validos.sample(2)
        roles=["local","visitante"]

        for i,(_,p) in enumerate(seleccion.iterrows()):
            data.append({
                "id_evento": e["id_evento"],
                "id_participante": p["id_participante"],
                "rol": roles[i]
            })

    return pd.DataFrame(data)


# =========================================================
# 13. APUESTA (CON MARGEN CASA)
# =========================================================
def generar_apuesta(ticket_df, opcion_df, usuarios_df):
    HOUSE_EDGE = 0.07  # margen de la casa, 7%

    data = []
    ida = 1

    for _, t in ticket_df.iterrows():

        usuario = usuarios_df.loc[
            usuarios_df["id_usuario"] == t["usuario_id_usuario"]
        ].iloc[0]

        perfil = usuario["perfil"]
        base = t["fecha_hora"]

        n = 1 if t["tipo_ticket"] == "simple" else \
            random.randint(2, 6) if t["tipo_ticket"] == "combinada" else \
            random.randint(3, 10)

        monto_total = 0.0
        cuota_total = 1.0

        for _ in range(n):

            fecha_apuesta = base + timedelta(minutes=random.randint(1, 10080))

            # definir monto base y probabilidad esperada según perfil
            if perfil == "casual":
                monto = random.uniform(500, 8000)
                win_prob = 0.22
            elif perfil == "medio":
                monto = random.uniform(5000, 30000)
                win_prob = 0.30
            else:
                monto = random.uniform(20000, 120000)
                win_prob = 0.38

            # cuota justa = 1 / prob_real
            cuota_base = random.uniform(1.2, 6.5)
            prob_real = 1 / cuota_base
            # ajustar probabilidad real con margen de la casa
            prob = prob_real * (1 - HOUSE_EDGE)

            resultado = random.choices(
                ["ganado", "perdido"],
                [prob, 1 - prob]
            )[0]

            # ganancia solo si gana, y con margen de la casa
            if resultado == "ganado":
                ganancia = round(monto * cuota_base * (1 - HOUSE_EDGE), 2)
            else:
                ganancia = 0

            monto_total += monto
            cuota_total *= cuota_base  # acumulación real de cuotas

            data.append({
                "id_apuesta": ida,
                "cuota_tomada": round(cuota_base, 2),
                "monto_apostado": round(monto, 2),
                "resultado": resultado,
                "ganancia_calculada": ganancia,
                "fecha_hora": fecha_apuesta,
                "ticket_id_ticket": t["id_ticket"],
                "opcion_mercado_id_opcion_mercado":
                    random.choice(opcion_df["id_opcion_mercado"].tolist())
            })

            ida += 1

        # -------------------------
        # LIMITES DE SEGURIDAD
        # -------------------------
        cuota_total = round(min(cuota_total, 500), 2)
        ganancia_estimada = round(
            min(monto_total * cuota_total * (1 - HOUSE_EDGE), 50_000_000),
            2
        )

        ticket_df.loc[
            ticket_df["id_ticket"] == t["id_ticket"],
            "monto_total"
        ] = round(monto_total, 2)

        ticket_df.loc[
            ticket_df["id_ticket"] == t["id_ticket"],
            "cuota_total"
        ] = cuota_total

        ticket_df.loc[
            ticket_df["id_ticket"] == t["id_ticket"],
            "ganancia_estimada"
        ] = ganancia_estimada

    return pd.DataFrame(data), ticket_df

# =========================================================
# EJECUCIÓN
# =========================================================

df_usuario = generar_usuario()
df_cuenta = generar_cuenta(df_usuario)
df_mp = generar_metodo_pago(df_usuario)
df_transaccion = generar_transaccion(df_usuario, df_mp)

df_liga = generar_liga()
df_evento = generar_evento(df_liga)
df_participante = generar_participante()
df_ep = generar_evento_participante(df_evento, df_participante)

df_mercado = generar_mercado(df_evento)
df_opcion = generar_opcion_mercado(df_mercado)
df_historial = generar_historial(df_opcion)

df_ticket = generar_ticket(df_usuario)
df_apuesta, df_ticket = generar_apuesta(df_ticket, df_opcion, df_usuario)

df_usuario.to_sql("usuario", engine, if_exists="append", index=False)
df_cuenta.to_sql("cuenta", engine, if_exists="append", index=False)
df_mp.to_sql("metodo_pago", engine, if_exists="append", index=False)
df_transaccion.to_sql("transaccion", engine, if_exists="append", index=False)
df_liga.to_sql("liga", engine, if_exists="append", index=False)
df_evento.to_sql("evento", engine, if_exists="append", index=False)
df_participante.to_sql("participante", engine, if_exists="append", index=False)
df_ep.to_sql("evento_participante", engine, if_exists="append", index=False)
df_mercado.to_sql("mercado", engine, if_exists="append", index=False)
df_opcion.to_sql("opcion_mercado", engine, if_exists="append", index=False)
df_historial.to_sql("historial_cuotas", engine, if_exists="append", index=False)
df_ticket.to_sql("ticket", engine, if_exists="append", index=False)
df_apuesta.to_sql("apuesta", engine, if_exists="append", index=False)

print("✔ 13 TABLAS INSERTADAS CORRECTAMENTE")