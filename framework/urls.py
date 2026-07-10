IMPORTANT_PAGES = [
    "/es/",
    "/ua/",
    "/es/servicios/",
    "/es/contacto/",
    "/es/faq/",
    "/es/residencia-espana/",
    "/es/nacionalidad-espanola/",
    "/es/homologacion-titulos/",
    "/es/apostilla-documentos/",
    "/es/traducciones-juradas/",
    "/ua/kontakty/",
    "/ua/poslugy/",
]

SPANISH_SERVICE_PAGES = [
    "/es/residencia-espana/",
    "/es/nacionalidad-espanola/",
    "/es/homologacion-titulos/",
    "/es/apostilla-documentos/",
    "/es/traducciones-juradas/",
    "/es/asilo-espana/",
    "/es/antecedentes-penales/",
    "/es/ayudas-sociales/",
    "/es/declaracion-renta/",
    "/es/seguridad-social/",
]

UKRAINIAN_CORE_PAGES = ["/ua/", "/ua/poslugy/", "/ua/kontakty/"]

EXPECTED_REDIRECTS = {
    "/": "/es/",
    "/index.html": "/es/",
    "/?lang=es": "/es/",
    "/?lang=uk": "/ua/",
    "/?lang=ua": "/ua/",
    "/uk": "/ua/",
    "/uk/": "/ua/",
    "/residencia-espana.html": "/es/residencia-espana/",
    "/nacionalidad-espanola.html": "/es/nacionalidad-espanola/",
    "/homologacion-titulos.html": "/es/homologacion-titulos/",
    "/apostilla-documentos.html": "/es/apostilla-documentos/",
    "/traducciones-juradas.html": "/es/traducciones-juradas/",
}

MULTILINGUAL_PAIRS = [
    ("/es/", "/ua/"),
    ("/es/contacto/", "/ua/kontakty/"),
    ("/es/servicios/", "/ua/poslugy/"),
]

SERVICE_PAGES_ES = SPANISH_SERVICE_PAGES[:5]

LEGAL_PAGES = ["/es/privacidad/", "/es/aviso-legal/", "/es/cookies/"]
CONTACT_PAGES = ["/es/contacto/", "/ua/kontakty/"]
NEWS_INDEX_PAGES = ["/es/noticias/", "/ua/novyny/"]
