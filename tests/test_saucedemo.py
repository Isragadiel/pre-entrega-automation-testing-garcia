from selenium.webdriver.common.by import By

from utils.helpers import (
    iniciar_driver,
    login,
    screenshot_error
)

def test_login_exitoso():

    driver = iniciar_driver()

    try:

        login(
            driver,
            "standard_user",
            "secret_sauce"
        )

        assert "inventory.html" in driver.current_url

        titulo = driver.find_element(
            By.CLASS_NAME,
            "title"
        ).text

        assert titulo == "Products"

    except Exception:

        screenshot_error(driver, "error_login")

        raise

    finally:

        driver.quit()

    
def test_catalogo_productos():

    driver = iniciar_driver()

    login(
        driver,
        "standard_user",
        "secret_sauce"
    )

    titulo = driver.find_element(By.CLASS_NAME, "title").text

    assert titulo == "Products"

    productos = driver.find_elements(
        By.CLASS_NAME,
        "inventory_item"
    )

    assert len(productos) > 0

    primer_nombre = driver.find_element(
        By.CLASS_NAME,
        "inventory_item_name"
    ).text

    primer_precio = driver.find_element(
        By.CLASS_NAME,
        "inventory_item_price"
    ).text

    print(f"\nProducto: {primer_nombre}")
    print(f"Precio: {primer_precio}")

    menu = driver.find_element(
        By.ID,
        "react-burger-menu-btn"
    )

    filtro = driver.find_element(
        By.CLASS_NAME,
        "product_sort_container"
    )

    assert menu.is_displayed()

    assert filtro.is_displayed()

    driver.quit()

def test_agregar_producto_carrito():

    driver = iniciar_driver()

    login(
        driver,
        "standard_user",
        "secret_sauce"
    )

    boton_agregar = driver.find_element(
        By.XPATH,
        "(//button[contains(text(),'Add to cart')])[1]"
    )

    boton_agregar.click()

    carrito_badge = driver.find_element(
        By.CLASS_NAME,
        "shopping_cart_badge"
    )

    assert carrito_badge.text == "1"

    driver.find_element(
        By.CLASS_NAME,
        "shopping_cart_link"
    ).click()

    producto_carrito = driver.find_element(
        By.CLASS_NAME,
        "inventory_item_name"
    )

    assert producto_carrito.is_displayed()

    driver.quit()