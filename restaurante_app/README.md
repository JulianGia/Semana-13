# restaurante_app — Semana 13

Nombre:JOSE JULIAN GIA NARANJO

## Propósito

Esta semana inicia la transición de `restaurante_app` de consola a interfaz
gráfica con Tkinter. Es una base simplificada: solo maneja productos y
usuarios, y permite un acceso simulado (login) para llegar a una pantalla
principal donde se listan esos datos. Ventas y el resto de operaciones de
las semanas anteriores se irán incorporando en las próximas entregas.

## Estructura

```
restaurante_app/
├── datos/
│   ├── productos.json
│   └── usuarios.json
├── modelos/
│   ├── producto.py
│   └── usuario.py
├── servicios/
│   ├── archivo_servicio.py
│   └── restaurante_servicio.py
├── ui/
│   ├── login_view.py
│   └── main_view.py
└── main.py
```

- **producto.py**: clase Producto con validaciones y `desde_diccionario()`.
- **usuario.py**: clase Usuario, ahora incluye `usuario` y `contrasena` para
  el login simulado.
- **archivo_servicio.py**: lee `productos.json` y `usuarios.json`.
- **restaurante_servicio.py**: guarda los productos y usuarios cargados, y
  expone `validar_acceso()`, `listar_productos()` y `listar_usuarios()`. Las
  vistas nunca leen los JSON directamente, siempre pasan por este servicio.
- **login_view.py**: pantalla de acceso con campos de usuario y contraseña,
  y un mensaje de error si los campos están vacíos o las credenciales no
  coinciden.
- **main_view.py**: pantalla principal con botones para ver Productos,
  Usuarios y una opción "Ventas (pendiente)" que indica que esa parte
  todavía no está implementada gráficamente.
- **main.py**: crea una única ventana de Tkinter, prepara los servicios y
  cambia entre `LoginView` y `MainView`.

## Flujo de la aplicación

```
main.py crea la ventana y los servicios
        ↓
LoginView
        ↓
Se valida usuario y contraseña con RestauranteServicio
        ↓
MainView (productos / usuarios / ventas pendiente)
        ↓
Cerrar sesión → vuelve a LoginView
```

## Cómo ejecutarlo

```bash
python main.py
```

Usuario de prueba incluido en `usuarios.json`:
- Usuario: `ana`
- Contraseña: `1234`

## Pruebas realizadas

Se probó dejar los campos de login vacíos y con credenciales incorrectas,
verificando que se muestre el mensaje de error correspondiente. Con las
credenciales correctas se pasó a la pantalla principal, donde se comprobó
que la opción Productos muestra los productos de `productos.json` y la
opción Usuarios muestra los usuarios de `usuarios.json`. También se probó
"Cerrar sesión", confirmando que regresa a la pantalla de login dentro de
la misma ventana.
