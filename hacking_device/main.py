from graphics import Canvas
from random import sample
import random
import time

# Constantes de diseño
CANVAS_WIDTH = 600
CANVAS_HEIGHT = 600
COLOR_PRIMARY = '#00FF00'
COLOR_BG = '#0a0a0a'
COLOR_CORRECT = '#00cc44'
COLOR_PARTIAL = '#ffdd33'
COLOR_WRONG = '#ff3333'
COLOR_TEXT = '#FFFFFF'
FONT_MAIN = 'Ubuntu Mono'

def cargar_palabras():
    import json
    with open('palabras_5_letras.txt', 'r', encoding='utf-8') as archivo:
        contenido = archivo.read()
    
    
    palabras = json.loads(contenido)
    
    
    palabras = [palabra.strip().lower() for palabra in palabras if len(palabra.strip()) == 5]
    
    return palabras
    

def elegir_palabra_aleatoria(palabras):
    return random.choice(palabras)

def generar_numero_aleatorio_sin_repetir():
    digitos = sample(range(10), 6)
    codigo = ''.join(str(d) for d in digitos)
    return codigo

def crear_rectangulo_redondeado(canvas, x, y, ancho, altura, color, relleno=False):
    """Crea un rectángulo con bordes redondeados"""
    radio = 8
    
    if relleno:
        canvas.create_rectangle(x + radio, y, x + ancho - radio, y + altura, color)
        canvas.create_rectangle(x, y + radio, x + ancho, y + altura - radio, color)
        
        for i in range(radio):
            offset = radio - i
            canvas.create_line(x + offset, y + i, x + ancho - offset, y + i, color=color)
            canvas.create_line(x + offset, y + altura - i, x + ancho - offset, y + altura - i, color=color)
    else:
        canvas.create_line(x + radio, y, x + ancho - radio, y, color=color)
        canvas.create_line(x + radio, y + altura, x + ancho - radio, y + altura, color=color)
        canvas.create_line(x, y + radio, x, y + altura - radio, color=color)
        canvas.create_line(x + ancho, y + radio, x + ancho, y + altura - radio, color=color)
        canvas.create_line(x, y + radio, x + radio, y, color=color)
        canvas.create_line(x + ancho - radio, y, x + ancho, y + radio, color=color)
        canvas.create_line(x, y + altura - radio, x + radio, y + altura, color=color)
        canvas.create_line(x + ancho - radio, y + altura, x + ancho, y + altura - radio, color=color)

def animacion_carga(canvas):
    """Animación de carga"""
    x_centro = CANVAS_WIDTH / 6
    y_centro = CANVAS_HEIGHT / 3
    
    canvas.create_rectangle(0, 0, CANVAS_WIDTH, CANVAS_HEIGHT, COLOR_BG)
    
    # Titulo con efecto de sombra
    canvas.create_text(x_centro + 2, y_centro - 48, text='HACKING DEVICE', 
                      font=FONT_MAIN, font_size=48, color='#004400')
    canvas.create_text(x_centro, y_centro - 50, text='HACKING DEVICE', 
                      font=FONT_MAIN, font_size=48, color=COLOR_PRIMARY)
    
    # Barra de carga
    barra_ancho = 400
    barra_altura = 40
    barra_x = (CANVAS_WIDTH - barra_ancho) / 2
    barra_y = y_centro + 60
    
    crear_rectangulo_redondeado(canvas, barra_x, barra_y, barra_ancho, barra_altura, COLOR_PRIMARY)
    
    estado_text = canvas.create_text(x_centro, barra_y - 30, text='Inicializando sistema...', 
                                     font=FONT_MAIN, font_size=16, color=COLOR_PRIMARY)
    porcentaje_text = canvas.create_text(x_centro, barra_y + 70, text='0%', 
                                        font=FONT_MAIN, font_size=24, color=COLOR_PRIMARY)
    
    num_pasos = 20
    for i in range(num_pasos + 1):
        porcentaje = int((i / num_pasos) * 100)
        progreso_ancho = int((barra_ancho - 8) * (i / num_pasos))
        
        canvas.create_rectangle(barra_x + 4, barra_y + 4, 
                               barra_x + barra_ancho - 4, barra_y + barra_altura - 4, 
                               COLOR_BG)
        
        if progreso_ancho > 0:
            crear_rectangulo_redondeado(canvas, barra_x + 4, barra_y + 4, 
                                       progreso_ancho, barra_altura - 8, 
                                       COLOR_PRIMARY, relleno=True)
        
        canvas.delete(porcentaje_text)
        porcentaje_text = canvas.create_text(CANVAS_WIDTH/2, barra_y + 70, text=f'{porcentaje}%', 
                                            font=FONT_MAIN, font_size=24, color=COLOR_PRIMARY)
        
        if i == 5:
            canvas.delete(estado_text)
            estado_text = canvas.create_text(x_centro, barra_y - 30, 
                                            text='Estableciendo conexión...', 
                                            font=FONT_MAIN, font_size=16, color=COLOR_PRIMARY)
        elif i == 15:
            canvas.delete(estado_text)
            estado_text = canvas.create_text(x_centro, barra_y - 30, 
                                            text='Acceso autorizado', 
                                            font=FONT_MAIN, font_size=16, color=COLOR_PRIMARY)
        
        time.sleep(0.1)

def mostrar_menu(canvas):
    """Menú principal"""
    x_centro = CANVAS_WIDTH / 6
    y_centro = CANVAS_HEIGHT / 2
    
    canvas.clear()
    canvas.create_rectangle(0, 0, CANVAS_WIDTH, CANVAS_HEIGHT, COLOR_BG)
    
    # Titulo centrado
    titulo = 'HACKING DEVICE'
    canvas.create_text(x_centro + 2, y_centro - 148, text=titulo, 
                      font=FONT_MAIN, font_size=48, color='#004400')
    canvas.create_text(x_centro, y_centro - 150, text=titulo, 
                      font=FONT_MAIN, font_size=48, color=COLOR_PRIMARY)
    
    # Subtitulo
    canvas.create_text(x_centro, y_centro - 80, text='Selecciona el tipo de contraseña', 
                      font=FONT_MAIN, font_size=20, color=COLOR_TEXT)
    
    # Dimensiones de botones
    boton_ancho = 320
    boton_altura = 70
    espacio = 25
    
    # Boton 1
    y_boton1 = y_centro + 10
    x_boton = (x_centro + 150)  - boton_ancho / 2
    
    crear_rectangulo_redondeado(canvas, x_boton, y_boton1 - boton_altura/2,
                               boton_ancho, boton_altura, COLOR_PRIMARY)
    
    canvas.create_text(x_centro, y_boton1 - 10, text='1. CÓDIGOS NUMÉRICOS', 
                      font=FONT_MAIN, font_size=22, color=COLOR_PRIMARY)
    canvas.create_text(x_centro, y_boton1 + 15, text='6 dígitos', 
                      font=FONT_MAIN, font_size=14, color='#666666')
    
    # Boton 2
    y_boton2 = y_boton1 + boton_altura + espacio
    
    crear_rectangulo_redondeado(canvas, x_boton, y_boton2 - boton_altura/2,
                               boton_ancho, boton_altura, COLOR_PRIMARY)
    
    canvas.create_text(x_centro, y_boton2 - 10, text='2. PALABRAS', 
                      font=FONT_MAIN, font_size=22, color=COLOR_PRIMARY)
    canvas.create_text(x_centro, y_boton2 + 15, text='5 letras', 
                      font=FONT_MAIN, font_size=14, color='#666666')
    
    return y_boton1, y_boton2, boton_ancho, boton_altura

def esperar_opcion_con_clicks(canvas, y_boton1, y_boton2, boton_ancho, boton_altura):
    """Espera click del usuario"""
    x_centro = CANVAS_WIDTH / 2
    
    while True:
        click_info = canvas.get_last_click()
        if click_info is not None:
            x_click, y_click = click_info
            
            if (x_centro - boton_ancho/2 <= x_click <= x_centro + boton_ancho/2 and
                y_boton1 - boton_altura/2 <= y_click <= y_boton1 + boton_altura/2):
                return "number"
            
            if (x_centro - boton_ancho/2 <= x_click <= x_centro + boton_ancho/2 and
                y_boton2 - boton_altura/2 <= y_click <= y_boton2 + boton_altura/2):
                return "word"
        
        time.sleep(0.1)

def limpiar_y_preparar(canvas):
    """Prepara el canvas"""
    canvas.clear()
    canvas.create_rectangle(0, 0, CANVAS_WIDTH, CANVAS_HEIGHT, COLOR_BG)
    
   
    x_centro = CANVAS_WIDTH / 2
    canvas.create_text(x_centro + 2, 38, text='HACKING DEVICE', 
                      font=FONT_MAIN, font_size=32, color='#004400')
    canvas.create_text(x_centro, 36, text='HACKING DEVICE', 
                      font=FONT_MAIN, font_size=32, color=COLOR_PRIMARY)

def mostrar_instrucciones(canvas, palabra_o_numero):
    """Muestra las instrucciones"""
    x_inicio = 40
    y_inicio = 90
    
    crear_rectangulo_redondeado(canvas, 20, y_inicio - 10, CANVAS_WIDTH - 40, 160, COLOR_PRIMARY)
    
    canvas.create_text(x_inicio, y_inicio + 10, 
                      text='USER:', font=FONT_MAIN, font_size=18, color=COLOR_PRIMARY)
    
    canvas.create_rectangle(x_inicio, y_inicio + 35, x_inicio + 25, y_inicio + 50, COLOR_CORRECT)
    canvas.create_text(x_inicio + 40, y_inicio + 42, 
                      text='Posición correcta', font=FONT_MAIN, font_size=14, color=COLOR_TEXT)
    
    canvas.create_rectangle(x_inicio, y_inicio + 65, x_inicio + 25, y_inicio + 80, COLOR_PARTIAL)
    canvas.create_text(x_inicio + 40, y_inicio + 72, 
                      text='Presente pero mal ubicado', font=FONT_MAIN, font_size=14, color=COLOR_TEXT)
    
    canvas.create_rectangle(x_inicio, y_inicio + 95, x_inicio + 25, y_inicio + 110, COLOR_WRONG)
    canvas.create_text(x_inicio + 40, y_inicio + 102, 
                      text=f'No está en la {palabra_o_numero}', font=FONT_MAIN, font_size=14, color=COLOR_TEXT)
    
    mensaje = f"Ingresa un código de 6 dígitos" if palabra_o_numero == "combinación" else f"Ingresa una palabra de 5 letras"
    canvas.create_text(x_inicio, y_inicio + 130, 
                      text=mensaje, font=FONT_MAIN, font_size=16, color=COLOR_PRIMARY)

def mostrar_historial(canvas, historia, palabra_o_numero):
    """Muestra el historial de intentos"""
    y_inicio = 280
    tam_celda = 42
    espacio = 6
    
    num_chars = 6 if palabra_o_numero == "combinación" else 5
    
    ancho_total_celdas = num_chars * tam_celda + (num_chars - 1) * espacio
    margen_numeros = 40
    ancho_panel = ancho_total_celdas + margen_numeros + 40
    
    x_panel = (CANVAS_WIDTH - ancho_panel) / 2
    
    altura_panel = len(historia) * (tam_celda + espacio) + 50
    crear_rectangulo_redondeado(canvas, x_panel, y_inicio - 20, 
                                ancho_panel, altura_panel, COLOR_PRIMARY)
    
    canvas.create_text(x_panel + 20, y_inicio, 
                      text='INTENTOS:', font=FONT_MAIN, font_size=16, color=COLOR_PRIMARY)
    
    x_inicio_celdas = x_panel + margen_numeros
    
    for idx, (entrada, feedback) in enumerate(historia):
        y_fila = y_inicio + 30 + idx * (tam_celda + espacio)
        
        # Numero de intento
        canvas.create_text(x_panel + 20, y_fila + tam_celda/2, 
                          text=str(idx + 1), font=FONT_MAIN, font_size=16, color=COLOR_TEXT)
        
        for j, char in enumerate(entrada):
            x_celda = x_inicio_celdas + j * (tam_celda + espacio)
            
            # Celda de color
            canvas.create_rectangle(x_celda, y_fila, 
                                   x_celda + tam_celda, y_fila + tam_celda, 
                                   feedback[j])
            
            # Texto en la celda 
            char_mostrar = str(char).upper()
            canvas.create_text(x_celda + tam_celda/2, y_fila + tam_celda/2, 
                             text=char_mostrar, font=FONT_MAIN, font_size=18, 
                             color='#000000')

def mostrar_mensaje(canvas, mensaje, es_exito=True, combinacion=None, palabra_o_numero=None):
    """Muestra mensaje final"""
    canvas.clear()
    canvas.create_rectangle(0, 0, CANVAS_WIDTH, CANVAS_HEIGHT, COLOR_BG)
    
    x_centro = CANVAS_WIDTH / 6
    y_centro = CANVAS_HEIGHT / 3
    
    color = COLOR_CORRECT if es_exito else COLOR_WRONG
    
    # Mensaje principal
    canvas.create_text(x_centro + 2, y_centro - 2, text=mensaje, 
                      font=FONT_MAIN, font_size=38, color='#000000')
    canvas.create_text(x_centro, y_centro, text=mensaje, 
                      font=FONT_MAIN, font_size=38, color=color)
    
    # Submensaje
    submensaje = 'Acceso concedido' if es_exito else 'Intenta nuevamente'
    canvas.create_text(x_centro, y_centro + 50, text=submensaje, 
                      font=FONT_MAIN, font_size=20, color=COLOR_TEXT)
    
    # Mostrar respuesta si perdio
    if not es_exito and combinacion and palabra_o_numero:
        canvas.create_text(x_centro, y_centro + 100, 
                          text=f'La {palabra_o_numero} era: {str(combinacion).upper()}', 
                          font=FONT_MAIN, font_size=18, color=COLOR_PRIMARY)

def obtener_entrada_usuario(canvas, mensaje):
    """Obtiene entrada del usuario"""
    entrada = input(f"Ingrese la {mensaje}: ").strip().lower()
    return entrada

def obtener_feedback(combinacion, entrada_usuario):
    """Calcula el feedback"""
    combinacion_str = str(combinacion).lower()
    entrada_str = entrada_usuario.lower()
    feedback = [''] * len(entrada_str)
    combinacion_usada = [False] * len(combinacion_str)
    
    # Primera pasada: marcar las correctas (verdes)
    for i in range(len(entrada_str)):
        if i < len(combinacion_str) and entrada_str[i] == combinacion_str[i]:
            feedback[i] = COLOR_CORRECT
            combinacion_usada[i] = True
    
    # Segunda pasada: marcar las parciales (amarillas) y incorrectas (rojas)
    for i in range(len(entrada_str)):
        if feedback[i] == '':  # Si no está marcada como correcta
            char = entrada_str[i]
            encontrada = False
            
            # Buscar si existe en otra posición no usada
            for j in range(len(combinacion_str)):
                if not combinacion_usada[j] and combinacion_str[j] == char:
                    feedback[i] = COLOR_PARTIAL
                    combinacion_usada[j] = True
                    encontrada = True
                    break
            
            if not encontrada:
                feedback[i] = COLOR_WRONG
    
    return feedback


def juego(canvas, mode):
    """Lógica principal del juego"""
    palabra_o_numero = "palabra" if mode == 'word' else "combinación"
    
    if mode == 'number':
        combinacion = generar_numero_aleatorio_sin_repetir()
    else:
        palabras = cargar_palabras()
        combinacion = elegir_palabra_aleatoria(palabras)
    
    
    
    limpiar_y_preparar(canvas)
    mostrar_instrucciones(canvas, palabra_o_numero)
    
    intentos = 0
    max_intentos = 5
    historia = []
    
    while intentos < max_intentos:
        entrada_usuario = obtener_entrada_usuario(canvas, palabra_o_numero)
        
        # Validar longitud
        longitud_esperada = 6 if mode == 'number' else 5
        if len(entrada_usuario) != longitud_esperada:
            print(f"Error: Debes ingresar exactamente {longitud_esperada} caracteres")
            continue
        
        if entrada_usuario == str(combinacion).lower():
            historia.append((entrada_usuario, [COLOR_CORRECT] * len(entrada_usuario)))
            limpiar_y_preparar(canvas)
            mostrar_instrucciones(canvas, palabra_o_numero)
            mostrar_historial(canvas, historia, palabra_o_numero)
            time.sleep(1.5)
            mostrar_mensaje(canvas, "¡ACCESO CONCEDIDO!", True)
            time.sleep(3)
            return
        
        intentos += 1
        feedback = obtener_feedback(combinacion, entrada_usuario)
        historia.append((entrada_usuario, feedback))
        
        limpiar_y_preparar(canvas)
        mostrar_instrucciones(canvas, palabra_o_numero)
        mostrar_historial(canvas, historia, palabra_o_numero)
        
        print(f"Intento {intentos} de {max_intentos}")
    
    # Perdio el juego
    mostrar_mensaje(canvas, "ACCESO DENEGADO", False, combinacion, palabra_o_numero)
    time.sleep(5)

def main():
    canvas = Canvas(CANVAS_WIDTH, CANVAS_HEIGHT)
    canvas.set_canvas_background_color(COLOR_BG)
    
    animacion_carga(canvas)
    y_boton1, y_boton2, boton_ancho, boton_altura = mostrar_menu(canvas)
    seleccion = esperar_opcion_con_clicks(canvas, y_boton1, y_boton2, boton_ancho, boton_altura)
    
    if seleccion == "number":
        juego(canvas, mode='number')
    elif seleccion == "word":
        juego(canvas, mode='word')
    
    canvas.mainloop()

if __name__ == '__main__':
    main()