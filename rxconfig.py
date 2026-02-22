import reflex as rx

config = rx.Config(
    app_name="prueba_pag_inicio",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ]
)