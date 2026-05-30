# SmartMatch

API backend para compatibilidad entre personas con IA, Django REST Framework, MySQL y pipeline ML.

## Arranque

1. Crear un entorno virtual.
2. Instalar dependencias desde `requirements.txt`.
3. Configurar variables de entorno de base de datos MySQL.
4. Ejecutar migraciones cuando estén generadas.

## Estructura

- `smartmatch/`: configuración del proyecto Django.
- `apps/matchmaking/`: dominio, API, servicios y pruebas del motor de match.
