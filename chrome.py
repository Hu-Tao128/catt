#!/usr/bin/env python3

import pychromecast

print("🔍 Buscando Chromecasts...")

# Obtener los servicios Chromecast
services, browser = pychromecast.discovery.discover_chromecasts()

print(f"✅ Encontrados {len(services)} dispositivos:")

for i, service in enumerate(services):
    print(f"{i+1}. {service.friendly_name}")
    print(f"   IP: {service.host}")
    print(f"   Puerto: {service.port}")
    print(f"   UUID: {service.uuid}")
    print(f"   Modelo: {service.model_name}")
    print("---")

# Detener el descubrimiento
pychromecast.discovery.stop_discovery(browser)