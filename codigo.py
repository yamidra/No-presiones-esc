

from datetime import datetime
from pynput.keyboard import Key, Listener

# Se importan los elementos para usar fechas y horas

REG_FILE = "reg.txt"
num = 0

def format_log_entry(key):
    global num
    num += 1
    
    fecha_hora = datetime.now().strftime("%d/%m/%y %H:%M:%S")
    evento_id = f"evento_{num:03d}"

    return f"{fecha_hora} | {key} | {evento_id}"

# Termina Funcion donde se define el formato para el regisro

def on_press(key):
    log_entry = format_log_entry(key)
    
    print(log_entry)
    # Imprime en consola el registro que guardara en el archivo reg.txt
    
    with open(REG_FILE, "a", encoding="utf-8") as file:
        file.write(f"{log_entry}\n")
        #Guarda el registro en el archivo reg.txt
        
def on_release(key):
    if key == Key.esc:
        print("\nEl programa a finalizado.")
        # Agregue un aviso de que el programa finalizo
        return False

with Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()