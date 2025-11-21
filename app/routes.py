from flask import Blueprint, request, jsonify
from flask import render_template
import psycopg2
import psycopg2.extras



bp = Blueprint("main", __name__)

def get_conn():
    return psycopg2.connect(
        host="localhost",
        database="hurtosdb",
        user="daniel",
        password="1234",
        port=5432
    )

@bp.get("/dashboard")
def dashboard():
    return render_template("index.html")


@bp.get("/")
def index():
    return "API de Hurtos - Neiva funcionando"

@bp.get("/hurtos")
def get_hurtos():
    comuna = request.args.get("comuna")
    genero = request.args.get("genero")
    modalidad = request.args.get("modalidad")
    arma = request.args.get("arma")
    limite = request.args.get("limit", 300)

    query = "SELECT * FROM hurtos WHERE 1=1"
    params = []

    if comuna:
        query += " AND comuna ILIKE %s"
        params.append(f"%{comuna}%")

    if genero:
        query += " AND genero ILIKE %s"
        params.append(f"%{genero}%")

    if modalidad:
        query += " AND modalidad ILIKE %s"
        params.append(f"%{modalidad}%")

    if arma:
        query += " AND arma_medio ILIKE %s"
        params.append(f"%{arma}%")

    query += " LIMIT %s"
    params.append(limite)

    conn = get_conn()
    cursor = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cursor.execute(query, params)
    data = cursor.fetchall()
    cursor.close()
    conn.close()

    return jsonify(data)

@bp.get("/listas")
def obtener_listas():
    conn = get_conn()
    cursor = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)

    cursor.execute("SELECT DISTINCT comuna FROM hurtos ORDER BY comuna ASC")
    comunas = [row['comuna'] for row in cursor.fetchall() if row['comuna']]

    cursor.execute("SELECT DISTINCT modalidad FROM hurtos ORDER BY modalidad ASC")
    modalidades = [row['modalidad'] for row in cursor.fetchall() if row['modalidad']]

    cursor.execute("SELECT DISTINCT arma_medio FROM hurtos ORDER BY arma_medio ASC")
    armas = [row['arma_medio'] for row in cursor.fetchall() if row['arma_medio']]

    cursor.close()
    conn.close()

    return jsonify({
        "comunas": comunas,
        "modalidades": modalidades,
        "armas": armas
    })
