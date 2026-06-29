# PrecioYa

Plataforma de comparación de precios para Curanilahue.

## Instalación

1. Crear un entorno virtual:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

2. Instalar dependencias:

   ```powershell
   pip install -r requirements.txt
   ```

3. Copiar `.env.example` a `.env` y ajustar valores.

4. Ejecutar migraciones:

   ```powershell
   python manage.py migrate
   ```

5. Crear superusuario:

   ```powershell
   python manage.py createsuperuser
   ```

6. Ejecutar el servidor:

   ```powershell
   python manage.py runserver
   ```

## Estructura

- `users`: manejo de usuarios, comercios y autenticación.
- `shop`: productos, categorías y ofertas.
- `core`: vistas públicas y páginas principales.

## Características

- Registro de clientes y comercios.
- Aprobación de comercios por administrador.
- Validación de RUT chileno y email con dominio válido.
- Dashboard de comercio.
- Paginación, búsqueda y filtros.
