import re
import random

# Definimos la "base de conocimientos" y la personalidad del chatbot
# Las claves son expresiones regulares para capturar diferentes formas de preguntar
respuestas_sistemas_digitales = {
    r'.*(hola|saludos|buenos d[ií]as|buenas).*': [
        "¡Hola! Soy tu asistente experto en sistemas digitales. ¿En qué concepto te puedo ayudar hoy? Podemos hablar de álgebra de Boole, compuertas lógicas o arquitectura de computadores."
    ],
    r'.*(que|qué) es un sistema digital.*': [
        "Un sistema digital es un conjunto de dispositivos que procesan información en forma de valores discretos (normalmente ceros y unos). A diferencia de los sistemas analógicos, aquí trabajamos con estados binarios precisos. ¡Es la base de toda la computación moderna!"
    ],
    r'.*(compuerta|puerta) (logica|lógica).*': [
        "Las compuertas lógicas (como AND, OR, NOT) son los bloques de construcción básicos del hardware. Toman entradas binarias (niveles de voltaje alto o bajo) y producen una salida basada en reglas matemáticas. ¿Te gustaría saber sobre alguna compuerta en específico?"
    ],
    r'.*binario.*': [
        "El sistema binario es un sistema numérico de base 2. Solo usa dos dígitos: 0 y 1. Físicamente en un circuito, un '0' suele representar ausencia de voltaje (GND) y un '1' la presencia de voltaje (por ejemplo, 5V). Toda la información digital se reduce a esto."
    ],
    r'.*(microcontrolador|arduino).*': [
        "Un microcontrolador es básicamente una pequeña computadora en un solo circuito integrado. Contiene un procesador, memoria y periféricos de entrada/salida. Son ideales para aplicar la lógica digital al mundo físico, como encender LEDs o leer sensores."
    ],
    r'.*(adi[oó]s|chao|nos vemos|salir).*': [
        "¡Hasta luego! Recuerda: la lógica es irrefutable. ¡Éxitos compilando tus circuitos!"
    ]
}

def obtener_respuesta(texto_usuario):
    # Convertimos a minúsculas para facilitar la coincidencia
    texto_usuario = texto_usuario.lower()
    
    # Buscamos coincidencias en nuestro diccionario
    for patron, respuestas in respuestas_sistemas_digitales.items():
        if re.match(patron, texto_usuario):
            # Si coincide, devolvemos una respuesta aleatoria de esa categoría
            return random.choice(respuestas)
            
    # Respuesta por defecto si no entiende el comando (mantiene la personalidad)
    return "Interesante. Como experto en sistemas digitales, mi enfoque está estrictamente en los bits, señales discretas y circuitos. ¿Podrías reformular tu pregunta enfocada en ese tema?"

def iniciar_chatbot():
    print("="*50)
    print(" TERMINAL DE SISTEMAS DIGITALES INICIALIZADA ")
    print("="*50)
    print("(Escribe 'salir' para terminar la simulación)\n")
    
    while True:
        entrada = input("Usuario: ")
        
        if entrada.lower() in ['salir', 'exit', 'quit']:
            print("Chatbot: Apagando sistema. ¡Adiós!")
            break
            
        respuesta = obtener_respuesta(entrada)
        print(f"Chatbot: {respuesta}\n")

if __name__ == "__main__":
    iniciar_chatbot()