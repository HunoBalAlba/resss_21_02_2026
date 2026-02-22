import reflex as rx

# --- ESTADO (STATE) ---
class CalendarState(rx.State):
    # Estado actual de la aplicación
    selected_day: int = 12        # Día seleccionado por defecto
    selected_time: str = ""       # Hora seleccionada
    time_format: str = "12h"      # Formato de hora
    booking_confirmed: bool = False # Estado para mostrar confirmación

    #@rx.event
    def select_day(self, day: int):
        """Actualiza el día seleccionado."""
        self.selected_day = day
        # Al cambiar de día, podríamos limpiar la hora si fuera necesario
        # self.selected_time = "" 

    #@rx.event
    def select_time(self, time: str):
        """Actualiza la hora seleccionada."""
        self.selected_time = time

    #@rx.event
    def toggle_time_format(self):
        """Alterna entre formato 12h y 24h."""
        self.time_format = "24h" if self.time_format == "12h" else "12h"
    
    #@rx.event
    def confirm_booking(self):
        """Acción de confirmar la cita."""
        if self.selected_time:
            self.booking_confirmed = True
    
    @rx.event
    def reset_b(self):
        """Resetea el formulario."""
        self.selected_day = 1
        self.selected_time = ""
        self.booking_confirmed = False


# --- COMPONENTES (UI) ---

def day_button(day: int):
    """Componente para un botón de día del calendario."""
    return rx.button(
        str(day),
        # Color de fondo condicional: Azul si está seleccionado, blanco si no
        bg=rx.cond(
            CalendarState.selected_day == day,
            "blue.600", 
            "white"
        ),
        # Color de texto condicional: Blanco si está seleccionado, gris oscuro si no
        color=rx.cond(
            CalendarState.selected_day == day,
            "white",
            "gray.800"
        ),
        # Bordes y dimensiones
        border="1px solid #e2e8f0",
        border_radius="md",
        width="100%",
        height="3.5rem",
        # Tamaño de fuente
        font_size="sm",
        # Eventos
        on_click=lambda: CalendarState.select_day(day),
        # Efecto Hover
        _hover={
            "bg": rx.cond(
                CalendarState.selected_day == day,
                "blue.700",
                "gray.50"
            )
        },
        cursor="pointer"
    )

def time_slot_button(time_range: str):
    """Componente para un botón de horario."""
    return rx.button(
        time_range,
        width="100%",
        padding="0.75rem",
        margin_bottom="0.5rem",
        border="1px solid #e2e8f0",
        border_radius="lg",
        # Estilo condicional activo/inactivo
        bg=rx.cond(
            CalendarState.selected_time == time_range,
            "blue.600",
            "white"
        ),
        color=rx.cond(
            CalendarState.selected_time == time_range,
            "white",
            "gray.700"
        ),
        font_size="sm",
        font_weight="medium",
        text_align="left",
        align_items="center", # Alinear contenido a la izquierda
        justify_content="flex_start",
        # Eventos
        on_click=lambda: CalendarState.select_time(time_range),
        # Hover
        _hover={
            "bg": rx.cond(
                CalendarState.selected_time == time_range,
                "blue.700",
                "blue.50"
            )
        }
    )

def info_section() -> rx.Component:
    """Sección Izquierda: Información del evento."""
    return rx.box(
        rx.vstack(
            rx.heading(
                "Reflex Team",
                size="6",
                color="gray.900",
                margin_bottom="0"
            ),
            rx.text(
                "Demo With Reflex",
                color="blue.600",
                font_weight="semibold",
                margin_bottom="1.5rem"
            ),
            
            rx.text(
                "Reserva una llamada para obtener acceso a Reflex Build.",
                color="gray.500",
                line_height="1.6",
                margin_bottom="2rem"
            ),
            
            # Leyenda de duración y formato
            rx.vstack(
                rx.hstack(
                    rx.box(
                        width="0.5rem",
                        height="0.5rem",
                        bg="red.500",
                        border_radius="50%",
                    ),
                    rx.text("45 min", font_size="sm", color="gray.600"),
                    align_items="center",
                    gap="0.5rem"
                ),
                rx.hstack(
                    rx.box(
                        width="0.5rem",
                        height="0.5rem",
                        bg="blue.500",
                        border_radius="50%",
                    ),
                    rx.text("Videoconferencia", font_size="sm", color="gray.600"),
                    align_items="center",
                    gap="0.5rem"
                ),
                gap="0.5rem",
                align_items="flex_start",
                margin_bottom="2rem"
            ),
            
            # Zona horaria
            rx.hstack(
                rx.text("Zona horaria:", font_size="sm", color="gray.500"),
                rx.text("UTC", font_weight="bold", font_size="sm", color="gray.900"),
                align_items="center",
                gap="0.5rem"
            ),
            
            align_items="flex_start", # Alinear todo a la izquierda
            width="100%",
        ),
        padding="1.5rem",
        border_right="1px solid #e2e8f0",
        width="35%", # Ancho de la columna izquierda
        align_items="flex_start"
    )

def calendar_section() -> rx.Component:
    """Sección Central: Calendario."""
    return rx.box(
        rx.vstack(
            # Encabezado del Mes
            rx.hstack(
                rx.text(
                    "enero 2026",
                    font_weight="bold",
                    font_size="lg",
                    color="gray.900"
                ),
                rx.spacer(), # Empuja el botón a la derecha
                rx.button(
                    CalendarState.time_format,
                    size="1",
                    variant="outline",
                    on_click=CalendarState.toggle_time_format
                ),
                width="100%",
                align_items="center"
            ),
            
            # Cabecera de días de la semana
            rx.grid(
                rx.text("Mo", font_size="xs", font_weight="bold", color="gray.400", text_align="center"),
                rx.text("Tu", font_size="xs", font_weight="bold", color="gray.400", text_align="center"),
                rx.text("We", font_size="xs", font_weight="bold", color="gray.400", text_align="center"),
                rx.text("Th", font_size="xs", font_weight="bold", color="gray.400", text_align="center"),
                rx.text("Fr", font_size="xs", font_weight="bold", color="gray.400", text_align="center"),
                rx.text("Sa", font_size="xs", font_weight="bold", color="gray.400", text_align="center"),
                rx.text("Su", font_size="xs", font_weight="bold", color="gray.400", text_align="center"),
                columns="7",
                gap="2",
                padding_bottom="0.5rem",
                width="100%"
            ),
            
            # Grid de días (1 a 31)
            # Usamos un desempaquetado (*) para pasar la lista generada al grid
            rx.grid(
                *[day_button(i) for i in range(1, 32)],
                columns="7",
                gap="2",
                width="100%"
            ),
            
            align_items="stretch",
            width="100%"
        ),
        padding="1.5rem",
        width="35%", # Ancho de la columna central
        border_right="1px solid #e2e8f0"
    )

def slots_section() -> rx.Component:
    """Sección Derecha: Horarios disponibles."""
    return rx.box(
        rx.cond(
            CalendarState.booking_confirmed,
            # Vista de Éxito
            rx.box(
                rx.vstack(
                    rx.icon("check-circle", size=8, color="green.500", margin_bottom="1rem"),
                    rx.heading("¡Cita Agendada!", size="5", color="gray.900", text_align="center"),
                    rx.text(f"Día: {CalendarState.selected_day}", color="gray.500"),
                    rx.text(f"Hora: {CalendarState.selected_time}", color="gray.500"),
                    rx.button(
                        "Agendar otra",
                        on_click=CalendarState.reset_b,
                        variant="outline",
                        margin_top="1.5rem"
                    ),
                    align_items="center",
                    width="100%"
                ),
                width="100%"
            ),
            # Vista de Selección Normal
            rx.vstack(
                rx.text(
                    "Horarios disponibles",
                    font_weight="semibold",
                    color="gray.900",
                    margin_bottom="1rem"
                ),
                
                # Lista de horarios
                time_slot_button("6:30pm - 9:30pm"),
                time_slot_button("10:00am - 12:00pm"),
                time_slot_button("2:00pm - 4:00pm"),
                time_slot_button("4:30pm - 6:00pm"),
                time_slot_button("7:00pm - 8:30pm"),
                
                rx.spacer(), # Empuja el botón hacia abajo
                
                # Botón de Confirmación
                rx.button(
                    "Confirmar Cita",
                    bg="blue.600",
                    color="white",
                    width="100%",
                    padding="0.75rem",
                    border_radius="lg",
                    font_weight="bold",
                    # Deshabilitado si no hay hora seleccionada
                    is_disabled=(CalendarState.selected_time == ""),
                    # Hover si no está deshabilitado
                    _hover=rx.cond(
                        CalendarState.selected_time != "",
                        {"bg": "blue.700"},
                        {}
                    ),
                    on_click=CalendarState.confirm_booking
                ),
                
                align_items="stretch",
                width="100%"
            )
        ),
        padding="1.5rem",
        width="30%" # Ancho de la columna derecha
    )

# --- COMPONENTE PRINCIPAL ---

def calendar_page() -> rx.Component:
    """Página principal que contiene el calendario."""
    return rx.card(
        rx.hstack(
            info_section(),
            calendar_section(),
            slots_section(),
            align_items="flex_start", # Alinea las columnas arriba
            width="100%"
        ),
        # Estilos de la tarjeta principal
        shadow="lg",
        border="1px solid #e2e8f0",
        border_radius="xl",
        bg="white",
        width="100%",
        max_width="900px",
        padding="0",
        margin="auto"
    )

# Página raíz
def index_dos():
    return rx.center(
        calendar_page(),
        min_height="100vh",
        #bg="gray.50", # Fondo gris suave
        padding="2rem",
        position="relative"
    )

# # Configuración de la App
# app = rx.App()
# app.add_page(index, route="/", title="Reflex Booking")