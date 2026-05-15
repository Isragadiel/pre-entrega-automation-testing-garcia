# Pre Entrega Automation Testing

Proyecto de automatización web utilizando Selenium WebDriver y Python sobre el sitio SauceDemo.

## Tecnologías utilizadas

- Python
- Selenium WebDriver
- Pytest
- Pytest HTML
- WebDriver Manager
- Git y GitHub

---

## Estructura del proyecto

```bash
tests/
utils/
reports/
```

---

## Instalación

Clonar repositorio:

```bash
git clone URL_DEL_REPOSITORIO
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

---

## Ejecutar pruebas

```bash
pytest tests/test_saucedemo.py -v
```

---

## Generar reporte HTML

```bash
pytest tests/test_saucedemo.py -v --html=reports/reporte.html
```

---

## Funcionalidades automatizadas

- Login exitoso
- Validación de inventario
- Verificación de productos
- Validación de menú y filtros
- Agregar producto al carrito
- Verificación del carrito
- Capturas automáticas en caso de error