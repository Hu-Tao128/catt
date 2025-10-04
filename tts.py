#!/usr/bin/env python3

import pychromecast
from gtts import gTTS
import http.server
import socketserver
import threading
import time
import socket

CAST_IP = "192.168.0.10"

# Crear audio
tts = gTTS("Ya pasaron 15 minutos May", lang='es')
tts.save("mensaje.mp3")

# Servidor
def start_server():
    with socketserver.TCPServer(("", 8000), http.server.SimpleHTTPRequestHandler) as httpd:
        print("🌐 Servidor listo")
        httpd.serve_forever()

threading.Thread(target=start_server, daemon=True).start()
time.sleep(3)

# IP local
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.connect(("8.8.8.8", 80))
local_ip = s.getsockname()[0]
s.close()

try:
    # Buscar dispositivo
    chromecasts, browser = pychromecast.get_chromecasts()
    cast_device = None
    
    for cc in chromecasts:
        if hasattr(cc, 'cast_info') and cc.cast_info.host == CAST_IP:
            cast_device = cc
            break
    
    if not cast_device:
        print("❌ Dispositivo no encontrado")
        exit()
    
    print(f"🔗 Conectando a {cast_device.name}...")
    cast_device.wait()
    print("✅ Conectado!")
    
    # Esperar a que esté listo
    time.sleep(2)
    
    # Reproducir con play_media correctamente
    mc = cast_device.media_controller
    audio_url = f"http://{local_ip}:8000/mensaje.mp3"
    # audio_url = f"https://www.youtube.com/watch?v=8Bu3N-2tA_0&list=RD8Bu3N-2tA_0&start_radio=1"
    
    print(f"📻 Reproduciendo: {audio_url}")
    
    # Usar block=True para esperar a que se cargue
    mc.play_media(audio_url, "audio/mp3", stream_type="BUFFERED", autoplay=True)
    
    time.sleep(5)
    print("Sonando...")
    
    # Esperar
    time.sleep(10)
    
    pychromecast.discovery.stop_discovery(browser)
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()

print("🎉 Fin")