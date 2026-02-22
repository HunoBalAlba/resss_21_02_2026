import reflex as rx

# --- Estado (State) ---
class CalendarState(rx.State):
    selected_date: str = "12" # Fecha seleccionada por defecto (del 1 al 31)
    selected_time: str = ""    # Hora seleccionada
    is_24h_format: bool = False # Formato de hora

    def select_date(self, date: str):
        self.selected_date = date

    def select_time(self, time: str):
        self.selected_time = time

    def toggle_format(self):
        self.is_24h_format = not self.is_24h_format

# --- Componentes UI ---

def calendar_day(day: int):
    """Genera un día individual del calendario."""
    return rx.button(
        str(day),
        # Estilo condicional: Si es el día seleccionado, color de fondo azul, sino blanco
        bg=rx.cond(
            CalendarState.selected_date == str(day),
            "blue.600",
            "white"
        ),
        color=rx.cond(
            CalendarState.selected_date == str(day),
            "white",
            "gray.800"
        ),
        border="1px solid #e2e8f0",
        border_radius="md",
        padding="0.5rem",
        width="100%",
        height="3rem",
        on_click=lambda: CalendarState.select_date(str(day)),
        _hover={
            "bg": rx.cond(
                CalendarState.selected_date == str(day),
                "blue.700",
                "gray.50"
            )
        },
        cursor="pointer"
    )

def time_slot(start: str, end: str):
    """Genera un botón de franja horaria."""
    return rx.button(
        f"{start} - {end}",
        width="100%",
        padding="0.75rem",
        margin_bottom="0.5rem",
        border="1px solid #e2e8f0",
        border_radius="lg",
        bg=rx.cond(
            CalendarState.selected_time == f"{start} - {end}",
            "blue.600",
            "white"
        ),
        color=rx.cond(
            CalendarState.selected_time == f"{start} - {end}",
            "white",
            "gray.700"
        ),
        font_size="sm",
        font_weight="medium",
        _hover={
            "bg": rx.cond(
                CalendarState.selected_time == f"{start} - {end}",
                "blue.700",
                "blue.50"
            )
        },
        on_click=lambda: CalendarState.select_time(f"{start} - {end}"),
        text_align="left",
        justify_content="flex_start"
    )

def calendar_view() -> rx.Component:
    """Vista principal del calendario."""
    return rx.card(
        rx.hstack(
            # --- COLUMNA IZQUIERDA: Info ---
            rx.box(
                rx.vstack(
                    rx.heading("Reflex Team", size="6", color="gray.900"),
                    rx.text("Demo With Reflex", color="blue.600", font_weight="semibold", margin_bottom="1rem"),
                    
                    rx.text(
                        "Reserva una llamada para obtener acceso.",
                        color="gray.500",
                        line_height="1.5",
                        margin_bottom="2rem"
                    ),
                    
                    rx.vstack(
                        rx.hstack(
                            rx.box(width="0.5rem", height="0.5rem", bg="red.500", border_radius="50%"),
                            rx.text("45 min", font_size="sm", color="gray.600"),
                            align_items="center",
                            gap="0.5rem"
                        ),
                        rx.hstack(
                            rx.box(width="0.5rem", height="0.5rem", bg="blue.500", border_radius="50%"),
                            rx.text("Videoconferencia", font_size="sm", color="gray.600"),
                            align_items="center",
                            gap="0.5rem"
                        ),
                        gap="0.5rem",
                        align_items="flex_start",
                        margin_bottom="2rem"
                    ),
                    
                    rx.hstack(
                        rx.text("Zona horaria:", font_size="sm", color="gray.500"),
                        rx.text("UTC", font_weight="bold", font_size="sm", color="gray.900"),
                        align_items="center",
                        gap="0.5rem"
                    ),
                    
                    padding="1.5rem",
                    border_right="1px solid #e2e8f0",
                    width="30%", # Aproximado para escritorio
                    align_items="flex_start",
                    min_width="250px"
                ),
            ),
            
            # --- COLUMNA CENTRAL: Calendario ---
            rx.box(
                rx.vstack(
                    # Encabezado del mes
                    rx.hstack(
                        rx.text("enero 2026", font_weight="bold", font_size="lg", color="gray.900"),
                        rx.spacer(),
                        rx.button(
                            rx.cond(
                                CalendarState.is_24h_format,
                                "24hs",
                                "12h"
                            ),
                            size="1",
                            variant="outline",
                            on_click=CalendarState.toggle_format
                        ),
                        width="100%",
                        align_items="center"
                    ),
                    
                    # Días de la semana
                    rx.grid(
                        rx.text("Mo", font_size="sm", font_weight="bold", color="gray.400", text_align="center"),
                        rx.text("Tu", font_size="sm", font_weight="bold", color="gray.400", text_align="center"),
                        rx.text("We", font_size="sm", font_weight="bold", color="gray.400", text_align="center"),
                        rx.text("Th", font_size="sm", font_weight="bold", color="gray.400", text_align="center"),
                        rx.text("Fr", font_size="sm", font_weight="bold", color="gray.400", text_align="center"),
                        rx.text("Sa", font_size="sm", font_weight="bold", color="gray.400", text_align="center"),
                        rx.text("Su", font_size="sm", font_weight="bold", color="gray.400", text_align="center"),
                        columns="7",
                        gap="0.25rem",
                        padding_bottom="0.5rem"
                    ),
                    
                    # Días del mes (Generados con un bucle foreach simulado o lista directa)
                    # En Reflex puro, usamos rx.foreach con una lista
                    rx.grid(
                        *[
                            calendar_day(i) for i in range(1, 32) # 1 al 31
                        ],
                        columns="7",
                        gap="0.25rem",
                        width="100%"
                    ),
                    
                    align_items="stretch",
                    width="100%"
                ),
                padding="1.5rem",
                width="40%",
                border_right="1px solid #e2e8f0"
            ),
            
            # --- COLUMNA DERECHA: Horarios ---
            rx.box(
                rx.vstack(
                    rx.text("Horarios disponibles", font_weight="semibold", color="gray.900", margin_bottom="1rem"),
                    
                    time_slot("6:30pm", "9:30pm"),
                    time_slot("10:00am", "12:00pm"),
                    time_slot("2:00pm", "4:00pm"),
                    time_slot("4:30pm", "6:00pm"),
                    
                    # Botón de confirmación
                    rx.spacer(),
                    rx.button(
                        "Confirmar Cita",
                        bg="blue.600",
                        color="white",
                        width="100%",
                        padding="0.75rem",
                        border_radius="lg",
                        font_weight="bold",
                        is_disabled=CalendarState.selected_time == "",
                        _hover={"bg": "blue.700"}
                    ),
                    
                    align_items="stretch",
                    width="100%"
                ),
                padding="1.5rem",
                width="30%",
                min_width="200px"
            ),
            
            # Configuración general del contenedor
            align_items="flex_start",
            padding="0",
            width="100%",
            overflow="hidden",
        ),
        # Configuración de la tarjeta principal
        shadow="lg",
        border="1px solid #e2e8f0",
        border_radius="xl",
        #bg="white",
        width="100%",
        max_width="900px",
        margin="auto"
    )

# Página de ejemplo para probar
def index_pp():
    return rx.center(
        calendar_view(),
        min_height="100vh",
        #bg="gray.50",
        padding="2rem"
    )

# # Configuración de la App
# app = rx.App()
# app.add_page(index, route="/", title="Calendario Cita")