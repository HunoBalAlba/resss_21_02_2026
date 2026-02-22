import reflex as rx
import datetime

# --- Constantes y Datos ---

MONTH_NAMES = [
    "enero", "febrero", "marzo", "abril", "mayo", "junio",
    "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"
]

DAYS_OF_WEEK = ["DOM", "LUN", "MAR", "MIE", "JUE", "VIE", "SAB"]

WEEK_DATA = [
    {
        "dayName": "LUN",
        "date": 13,
        "slots": [
            {"time": "6:30pm", "available": True, "highlighted": False},
            {"time": "7:00pm", "available": True, "highlighted": False},
            {"time": "7:30pm", "available": True, "highlighted": False},
            {"time": "8:00pm", "available": True, "highlighted": False},
            {"time": "8:30pm", "available": True, "highlighted": False},
            {"time": "9:00pm", "available": True, "highlighted": False},
            {"time": "9:30pm", "available": True, "highlighted": False},
        ],
    },
    {
        "dayName": "MAR",
        "date": 13,
        "slots": [
            {"time": "2:00pm", "available": True},
            {"time": "2:30pm", "available": True},
            {"time": "3:00pm", "available": True},
            {"time": "3:30pm", "available": True},
            {"time": "4:00pm", "available": True},
            {"time": "4:30pm", "available": True},
            {"time": "5:00pm", "available": True},
            {"time": "5:30pm", "available": True},
            {"time": "6:00pm", "available": True},
            {"time": "6:30pm", "available": True},
            {"time": "7:00pm", "available": True},
            {"time": "7:30pm", "available": True},
            {"time": "8:00pm", "available": True},
            {"time": "8:30pm", "available": True},
            {"time": "9:00pm", "available": True},
            {"time": "9:30pm", "available": True},
        ],
    },
    {
        "dayName": "MIE",
        "date": 14,
        "slots": [
            {"time": "2:00pm", "available": True},
            {"time": "2:30pm", "available": True},
            {"time": "3:30pm", "available": True},
            {"time": "4:00pm", "available": True},
            {"time": "5:00pm", "available": True},
            {"time": "5:30pm", "available": True},
            {"time": "6:00pm", "available": True, "highlighted": True},
            {"time": "6:30pm", "available": True},
            {"time": "7:00pm", "available": True},
            {"time": "7:30pm", "available": True},
            {"time": "8:00pm", "available": True},
            {"time": "8:30pm", "available": True},
            {"time": "9:00pm", "available": True},
            {"time": "9:30pm", "available": True},
        ],
    },
    {
        "dayName": "JUE",
        "date": 15,
        "slots": [
            {"time": "2:30pm", "available": True},
            {"time": "3:00pm", "available": True},
            {"time": "4:00pm", "available": True},
            {"time": "4:30pm", "available": True},
            {"time": "5:30pm", "available": True},
            {"time": "6:00pm", "available": True},
            {"time": "6:30pm", "available": True},
            {"time": "7:00pm", "available": True},
            {"time": "7:30pm", "available": True},
            {"time": "8:00pm", "available": True},
            {"time": "9:00pm", "available": True},
        ],
    },
    {
        "dayName": "VIE",
        "date": 16,
        "slots": [
            {"time": "2:00pm", "available": True},
            {"time": "2:30pm", "available": True},
            {"time": "3:00pm", "available": True},
            {"time": "3:30pm", "available": True},
            {"time": "4:00pm", "available": True},
            {"time": "4:30pm", "available": True},
            {"time": "5:00pm", "available": True},
            {"time": "5:30pm", "available": True},
            {"time": "6:00pm", "available": True},
            {"time": "6:30pm", "available": True},
            {"time": "7:00pm", "available": True},
            {"time": "7:30pm", "available": True},
            {"time": "8:00pm", "available": True},
            {"time": "8:30pm", "available": True},
        ],
    },
    {
        "dayName": "LUN",
        "date": 19,
        "slots": [
            {"time": "2:30pm", "available": True},
            {"time": "3:00pm", "available": True},
            {"time": "3:30pm", "available": True},
            {"time": "4:00pm", "available": True},
            {"time": "4:30pm", "available": True},
            {"time": "5:00pm", "available": True},
            {"time": "5:30pm", "available": True},
            {"time": "6:00pm", "available": True},
            {"time": "6:30pm", "available": True},
            {"time": "7:00pm", "available": True},
            {"time": "7:30pm", "available": True},
            {"time": "8:00pm", "available": True},
            {"time": "8:30pm", "available": True},
            {"time": "9:30pm", "available": True},
        ],
    },
]


# --- Estado (State) ---

class State(rx.State):
    current_week: int = 0
    current_month: int = 0  # 0 = enero
    selected_day: int = 12
    suspend_calendar: bool = False

    def next_week(self):
        self.current_week += 1

    def prev_week(self):
        self.current_week -= 1

    def set_month(self, offset: int):
        self.current_month = (self.current_month + offset) % 12

    def set_day(self, day: int):
        self.selected_day = day

    def set_suspend_calendar(self, value: bool):
        self.suspend_calendar = value

    @rx.var
    def current_month_name(self) -> str:
        """Calcula el nombre del mes basado en el índice actual."""
        return MONTH_NAMES[self.current_month]

    @rx.var
    def week_date_range(self) -> str:
        base_date = datetime.date(2026, 1, 12)
        week_offset = self.current_week * 7
        start_date = base_date + datetime.timedelta(days=week_offset)
        end_date = start_date + datetime.timedelta(days=6)

        months_short = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
        
        start_str = f"{months_short[start_date.month - 1]} {start_date.day}"
        end_str = f"{months_short[end_date.month - 1]} {end_date.day}"
        
        return f"{start_str}-{end_str}, {start_date.year}"

    @rx.var
    def calendar_grid_data(self) -> list:
        year = 2026
        month = self.current_month + 1 
        
        if month == 12:
            next_month = datetime.date(year + 1, 1, 1)
        else:
            next_month = datetime.date(year, month + 1, 1)
        days_in_month = (next_month - datetime.timedelta(days=1)).day
        
        first_day_py = datetime.date(year, month, 1).weekday()
        first_day_js = (first_day_py + 1) % 7 

        grid = []
        for _ in range(first_day_js):
            grid.append(None)
        
        for day in range(1, days_in_month + 1):
            grid.append(day)
            
        return grid


# --- Componentes ---

def calendar_header() -> rx.Component:
    return rx.hstack(
        # Navegación de fechas
        rx.hstack(
            rx.text(State.week_date_range, color="white", font_weight="medium"),
            rx.hstack(
                rx.button(
                    rx.icon("chevron-left", width="1rem", height="1rem"),
                    on_click=State.prev_week,
                    padding="0.375rem",
                    border_radius="0.25rem",
                    color="#9ca3af", # gray-400
                    _hover={"bg": "#1f2937", "color": "white"}, # gray-800
                    bg="transparent"
                ),
                rx.button(
                    rx.icon("chevron-right", width="1rem", height="1rem"),
                    on_click=State.next_week,
                    padding="0.375rem",
                    border_radius="0.25rem",
                    color="#9ca3af",
                    _hover={"bg": "#1f2937", "color": "white"},
                    bg="transparent"
                ),
                align_items="center",
                gap="0.25rem"
            ),
            align_items="center",
            gap="1rem"
        ),
        # Controles
        rx.hstack(
            # Switch Suspender
            rx.hstack(
                rx.switch(
                    id="suspend-calendar",
                    on_change=State.set_suspend_calendar,
                    color_scheme="blue"
                ),
                rx.text(
                    "Suspender mi calendario",
                    for_id="suspend-calendar",
                    font_size="0.875rem",
                    color="#d1d5db", # gray-300
                    cursor="pointer"
                ),
                align_items="center",
                gap="0.5rem"
            ),
            # Toggle 12h/24h
            rx.hstack(
                rx.button(
                    "12 h",
                    padding_x="0.75rem",
                    padding_y="0.25rem",
                    bg="#374151", # gray-700
                    color="white",
                    font_size="0.875rem",
                    border_radius="0.25rem"
                ),
                rx.button(
                    "24hs",
                    padding_x="0.75rem",
                    padding_y="0.25rem",
                    bg="transparent",
                    color="#9ca3af", # gray-400
                    font_size="0.875rem",
                    _hover={"color": "white"},
                ),
                bg="#1f2937", # gray-800
                padding="0.125rem",
                border_radius="0.25rem",
                align_items="center",
                gap="0.125rem"
            ),
            # Botones de vista
            rx.hstack(
                rx.button(
                    rx.icon("calendar", width="1rem", height="1rem"),
                    padding="0.5rem",
                    _hover={"bg": "#1f2937", "color": "white"},
                    bg="transparent",
                    color="#9ca3af",
                    border_radius="0.25rem"
                ),
                rx.button(
                    rx.icon("grid-3x3", width="1rem", height="1rem"),
                    padding="0.5rem",
                    bg="#1f2937", # gray-800 (active)
                    color="white",
                    border_radius="0.25rem"
                ),
                rx.button(
                    rx.icon("list", width="1rem", height="1rem"),
                    padding="0.5rem",
                    _hover={"bg": "#1f2937", "color": "white"},
                    bg="transparent",
                    color="#9ca3af",
                    border_radius="0.25rem"
                ),
                align_items="center",
                gap="0.125rem"
            ),
            align_items="center",
            gap="1rem"
        ),
        bg="#1a1a1a",
        border_bottom="1px solid #374151", # gray-800
        padding_x="1.5rem",
        padding_y="0.75rem",
        width="100%",
        justify_content="space_between",
        align_items="center"
    )

def calendar_sidebar() -> rx.Component:
    # Función auxiliar para renderizar cada día dentro de rx.foreach
    def render_day(day):
        return rx.cond(
            day != None,
            rx.button(
                str(day), # Convertimos a string para mostrar
                on_click=State.set_day(day),
                height="2rem",
                display="flex",
                align_items="center",
                justify_content="center",
                font_size="0.875rem",
                border_radius="0.25rem",
                bg=rx.cond(day == State.selected_day, "white", "transparent"),
                color=rx.cond(day == State.selected_day, "black", "#9ca3af"),
                _hover={"color": "white"}
            ),
            rx.box(height="2rem") # Celda vacía
        )

    return rx.box(
        # Header Sidebar
        rx.box(
            rx.hstack(
                rx.box(
                    "R",
                    width="2rem",
                    height="2rem",
                    bg="#2563eb", # blue-600
                    border_radius="0.25rem",
                    display="flex",
                    align_items="center",
                    justify_content="center",
                    color="white",
                    font_size="0.875rem",
                    font_weight="600"
                ),
                rx.text("Reflex Team", font_size="0.875rem", color="#9ca3af"),
                align_items="center",
                gap="0.5rem",
                margin_bottom="0.75rem"
            ),
            rx.heading(
                "Demo With Reflex", 
                color="white", 
                font_weight="semibold", 
                margin_bottom="0.25rem", 
                size="5"
            ),
            rx.text(
                "Book a call with the Reflex team to get access to latest features.",
                color="#9ca3af",
                font_size="0.75rem"
            ),
            padding="1rem",
            border_bottom="1px solid #374151"
        ),
        # Detalles del evento
        rx.box(
            rx.hstack(
                rx.icon("clock", width="1rem", height="1rem"),
                rx.text("30m", font_size="0.875rem", color="#d1d5db"),
                align_items="center",
                gap="0.5rem"
            ),
            rx.hstack(
                rx.icon("map-pin", width="1rem", height="1rem", margin_top="0.125rem"),
                rx.text("Aplicación por defecto del organizador", font_size="0.875rem", color="#d1d5db"),
                align_items="start",
                gap="0.5rem"
            ),
            rx.button(
                rx.hstack(
                    rx.icon("map-pin", width="1rem", height="1rem"),
                    rx.text("America/La Paz", font_size="0.875rem", color="#d1d5db"),
                    rx.icon("chevron-right", width="0.75rem", height="0.75rem"),
                    align_items="center",
                    gap="0.25rem"
                ),
                color="#d1d5db",
                _hover={"color": "white"},
                bg="transparent"
            ),
            padding="1rem",
            border_bottom="1px solid #374151",
            display="flex",
            flex_direction="column",
            gap="0.5rem"
        ),
        # Mini Calendario
        rx.box(
            rx.hstack(
                rx.text(f"{State.current_month_name} 2026", font_size="0.875rem", color="white"),
                rx.button(
                    rx.icon("chevron-right", width="1rem", height="1rem"),
                    on_click=lambda: State.set_month(1),
                    color="#9ca3af",
                    _hover={"color": "white"},
                    bg="transparent"
                ),
                justify_content="space_between",
                margin_bottom="1rem"
            ),
            # Días de la semana cabecera (lista estática, no necesita foreach)
            rx.grid(
                *[
                    rx.text(
                        day,
                        font_size="0.75rem",
                        color="#6b7280", # gray-500
                        height="1.5rem",
                        display="flex",
                        align_items="center",
                        justify_content="center"
                    )
                    for day in DAYS_OF_WEEK
                ],
                columns="7",
                gap="0.25rem",
                margin_bottom="0.5rem"
            ),
            # Grid de días (Lista dinámica, usa rx.foreach)
            rx.grid(
                rx.foreach(
                    State.calendar_grid_data,
                    render_day
                ),
                columns="7",
                gap="0.25rem"
            ),
            padding="1rem",
            flex="1",
            overflow_y="auto"
        ),
        width="16rem", # w-64
        bg="#1a1a1a",
        border_right="1px solid #374151",
        display="flex",
        flex_direction="column",
        height="100%",
        overflow="hidden"
    )

def week_view() -> rx.Component:
    # Slot individual
    def slot_button(slot):
        return rx.button(
            slot["time"],
            width="100%",
            padding_x="0.75rem",
            padding_y="0.5rem",
            border_radius="0.25rem",
            font_size="0.875rem",
            border="1px solid #374151", # gray-700
            bg=rx.cond(slot.get("highlighted"), "rgba(37, 99, 235, 0.1)", "transparent"),
            color=rx.cond(slot.get("highlighted"), "#60a5fa", "#9ca3af"), # blue-400 : gray-400
            _hover=rx.cond(
                slot.get("highlighted"),
                {"bg": "rgba(37, 99, 235, 0.2)"},
                {"bg": "#1f2937", "border_color": "#4b5563", "color": "white"} # gray-800, gray-600
            ),
            transition="all"
        )

    return rx.box(
        rx.box(
            rx.grid(
                *[
                    rx.box(
                        # Cabecera día
                        rx.box(
                            rx.text(f"{day['dayName']} {day['date']}", font_size="0.75rem", color="#6b7280", margin_bottom="0.25rem"),
                            text_align="center",
                            padding_bottom="0.5rem"
                        ),
                        # Slots
                        rx.vstack(
                            *[
                                slot_button(slot)
                                for slot in day["slots"]
                            ],
                            gap="0.5rem",
                            width="100%"
                        ),
                        display="flex",
                        flex_direction="column",
                        gap="0.5rem"
                    )
                    for day in WEEK_DATA
                ],
                columns="6",
                gap="0.75rem",
                width="100%"
            ),
            padding="1.5rem"
        ),
        flex="1",
        bg="#0d0d0d",
        overflow_y="auto",
        height="100%"
    )

# --- App Principal ---

def index_tt() -> rx.Component:
    return rx.box(
        # Sidebar
        calendar_sidebar(),
        # Main Content
        rx.box(
            calendar_header(),
            week_view(),
            flex="1",
            display="flex",
            flex_direction="column",
            overflow="hidden"
        ),
        display="flex",
        height="100vh",
        width="100%",
        bg="#0d0d0d",
        color="#f3f4f6" # gray-100
    )

# # Crear la aplicación
# app = rx.App()
# app.add_page(index)