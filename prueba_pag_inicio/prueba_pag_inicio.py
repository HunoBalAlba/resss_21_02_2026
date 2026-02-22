"""Welcome to Reflex! This file outlines the steps to create a basic app."""

import reflex as rx

from rxconfig import config

from prueba_pag_inicio.prueba_horario import index_pp

from prueba_pag_inicio.prueba_horario_dos import index_dos
from prueba_pag_inicio.prueba_horario_tres import index_tt
class State(rx.State):
    """The app state."""


def index() -> rx.Component:
    # Welcome Page (Index)
    return rx.container(
        rx.color_mode.button(position="top-right"),
        rx.vstack(
            rx.heading("Welcome to Reflex!", size="9"),
            rx.text(
                "Get started by editing ",
                rx.code(f"{config.app_name}/{config.app_name}.py"),
                size="5",
            ),
            rx.link(
                rx.button("Check out our docs!"),
                href="https://reflex.dev/docs/getting-started/introduction/",
                is_external=True,
            ),
            spacing="5",
            justify="center",
            min_height="85vh",
        ),
        index_pp(),
        rx.box(),
        index_dos(),
        index_tt(),
    )


app = rx.App()
app.add_page(index)
