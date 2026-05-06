# Evidencias de Ejecución

Esta carpeta contiene las capturas de pantalla de los resultados reales
de ejecución de los tres módulos del taller.

## Capturas requeridas

### Módulo 1 — JUnit 5
- `junit_maven_success.png` — consola con `BUILD SUCCESS` y `Tests run: 6`
- `jacoco_report.png` — reporte de cobertura JaCoCo en navegador

### Módulo 2 — Postman + Newman
- `postman_request_post.png` — interfaz Postman con request POST y 3/3 tests passed
- `newman_cli_output.png` — terminal con reporte Newman completo
- `newman_report.html` — reporte HTML generado por Newman (adjuntar archivo)

### Módulo 3 — Selenium
- `pytest_consola.png` — terminal con `5 passed in ~14s`
- `chrome_login_success.png` — navegador en el área segura tras login exitoso

## Cómo tomar las capturas

### JUnit
```bash
cd junit-rest
mvn test
# Tomar captura de la consola completa (incluye "BUILD SUCCESS")
```

### Newman
```bash
cd postman-api
newman run coleccion_usuarios.json --environment entorno_local.json --reporters cli,htmlextra
# Tomar captura de la salida completa en terminal
```

### Selenium
```bash
cd selenium-ui
# Para ver el navegador: comentar la línea headless en conftest.py
pytest tests/test_login.py -v
# Tomar captura de la consola con los 5 passed
```

---
*Taller AA2 — Pruebas y Calidad del Software, UTO 2026-1*
