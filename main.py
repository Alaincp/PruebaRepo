#framework principal
from fastapi import FastAPI

# Permite devolver páginas HTML
from fastapi.responses import HTMLResponse

# Permite usar archivos estáticos
# como imágenes, CSS y JavaScript
from fastapi.staticfiles import StaticFiles

# Permite trabajar con plantillas HTML usando Jinja2
from fastapi.templating import Jinja2Templates

# Request representa la petición del usuario
from fastapi.requests import Request


# Aquí se crea la aplicación principal
app = FastAPI()


# "static" será la ruta pública
# donde FastAPI buscará imágenes, CSS, JS, etc.

# Todo lo que esté dentro de la carpeta "static"
# podrá accederse desde el navegador.
app.mount("/static", StaticFiles(directory="static"), name="static")

# Aquí indicamos dónde están los archivos HTML
# Ejemplo:
# view/components/index.html
# view/components/animales.html
templates = Jinja2Templates(directory="view/components")


# Este diccionario simula una base de datos.

animales = {

    "perros": [

        {
            "nombre": "Golden Retriever",
            "descripcion": "Perro amigable, inteligente y excelente compañero familiar.",
            "imagen": "/static/images/golden.jpg"
        },

        {
            "nombre": "Husky Siberiano",
            "descripcion": "Perro fuerte, energético y resistente al frío.",
            "imagen": "/static/images/hus.jpg"
        },

        {
            "nombre": "Pug",
            "descripcion": "Perro pequeño, divertido y cariñoso.",
            "imagen": "/static/images/pug.jpg"
        },

        {
            "nombre": "Pastor Alemán",
            "descripcion": "Perro leal, protector y muy inteligente.",
            "imagen": "/static/images/pastor.jpg"
        },
        {
            "nombre": "Labrador",
            "descripcion": "Perro sociable y excelente para familias.",
            "imagen": "/static/images/labrador.jpg"
        },

        {
            "nombre": "Dálmata",
            "descripcion": "Perro activo y famoso por sus manchas.",
            "imagen": "/static/images/dalmata.jpg"
        }
    ],

    "gatos": [

        {
            "nombre": "Persa",
            "descripcion": "Gato elegante y tranquilo.",
            "imagen": "/static/images/persa.jpg"
        },

        {
            "nombre": "Siamés",
            "descripcion": "Gato inteligente y sociable.",
            "imagen": "/static/images/siames.jpg"
        },

        {
            "nombre": "Bengalí",
            "descripcion": "Gato activo y curioso.",
            "imagen": "/static/images/benga.jpg"
        },

        {
            "nombre": "Maine Coon",
            "descripcion": "Gato grande, amigable y muy peludo.",
            "imagen": "/static/images/maine.jpg"
        },

        {
            "nombre": "Azul Ruso",
            "descripcion": "Gato tranquilo y elegante de pelaje gris.",
            "imagen": "/static/images/azul.jpg"
        },

        {
            "nombre": "Scottish Fold",
            "descripcion": "Gato famoso por sus orejas dobladas.",
            "imagen": "/static/images/sco.jpg"
        }
    ],

    "conejos": [

        {
            "nombre": "Mini Lop",
            "descripcion": "Conejo pequeño y amigable.",
            "imagen": "/static/images/mini.jpg"
        },

        {
            "nombre": "Angora",
            "descripcion": "Conejo famoso por su pelaje suave.",
            "imagen": "/static/images/ango.jpg"
        },

        {
            "nombre": "Holandés",
            "descripcion": "Conejo tranquilo y doméstico.",
            "imagen": "/static/images/hola.jpg"
        },

        {
            "nombre": "Lionhead",
            "descripcion": "Conejo con abundante pelo alrededor de la cabeza.",
            "imagen": "/static/images/lion.jpg"
        },

        {
            "nombre": "Rex",
            "descripcion": "Conejo de pelaje corto y extremadamente suave.",
            "imagen": "/static/images/rex.jpg"
        },

        {
            "nombre": "Californiano",
            "descripcion": "Conejo tranquilo y muy popular como mascota.",
            "imagen": "/static/images/cali.jpg"
        }
    ]
}


# Cuando el usuario entra a:
# http://127.0.0.1:8000/
# Se ejecuta esta función.
# response_class=HTMLResponse
# indica que devolveremos HTML.
@app.get("/", response_class=HTMLResponse)

# async permite manejar múltiples peticiones
# de forma eficiente
async def inicio(request: Request):

    # Renderiza el archivo index.html
    return templates.TemplateResponse(

        # Archivo HTML
        "index.html",

        # Datos enviados al HTML
        {
            "request": request
        }
    )


# Esta ruta recibe una categoría dinámica.

@app.get("/animales/{categoria}", response_class=HTMLResponse)

async def mostrar_animales(

    # Objeto request necesario para Jinja2
    request: Request,

    # Categoría recibida desde la URL
    categoria: str
):

    # Busca la categoría dentro del diccionario.
    # Si no existe,
    # devuelve una lista vacía []
    lista_animales = animales.get(categoria, [])

    # Renderiza animales.html
    return templates.TemplateResponse(

        "animales.html",

        {
            "request": request,

            # Nombre de la categoría
            "categoria": categoria,

            # Lista de animales encontrada
            "animales": lista_animales
        }
    )