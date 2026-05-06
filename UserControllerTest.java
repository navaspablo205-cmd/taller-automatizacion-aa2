# .github/workflows/qa-suite.yml
#
# Pipeline CI/CD — Taller AA2: Automatización de Pruebas
# Ejecuta los tres módulos en secuencia en cada push a main.
# Si cualquier módulo falla, el pipeline se detiene.
#
# Orden: JUnit (< 1s) → Newman (~5s) → Selenium (~20s headless)
#
# Taller AA2 — Pruebas y Calidad del Software, UTO 2026-1
# Grupo: Torres · Urueña · Serrato · González

name: QA Suite — JUnit + Postman + Selenium

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:

  # ── MÓDULO 1: JUnit 5 + Spring Boot ─────────────────────────────────────
  junit-tests:
    name: "Módulo 1 · JUnit 5 (Juan Pablo Torres)"
    runs-on: ubuntu-latest

    steps:
      - name: Checkout del repositorio
        uses: actions/checkout@v4

      - name: Configurar Java 17 LTS
        uses: actions/setup-java@v4
        with:
          java-version: '17'
          distribution: 'temurin'
          cache: maven

      - name: Ejecutar tests JUnit con JaCoCo
        run: mvn test jacoco:report --no-transfer-progress
        working-directory: junit-rest

      - name: Subir reporte JaCoCo como artefacto
        uses: actions/upload-artifact@v4
        if: always()
        with:
          name: jacoco-report
          path: junit-rest/target/site/jacoco/

      - name: Subir reporte Surefire como artefacto
        uses: actions/upload-artifact@v4
        if: always()
        with:
          name: surefire-report
          path: junit-rest/target/surefire-reports/

  # ── MÓDULO 2: Postman + Newman ───────────────────────────────────────────
  postman-tests:
    name: "Módulo 2 · Newman (Yina Serrato)"
    runs-on: ubuntu-latest
    needs: junit-tests  # espera a que JUnit pase

    steps:
      - name: Checkout del repositorio
        uses: actions/checkout@v4

      - name: Configurar Java 17 (para levantar el servidor Spring Boot)
        uses: actions/setup-java@v4
        with:
          java-version: '17'
          distribution: 'temurin'
          cache: maven

      - name: Compilar y levantar Spring Boot en segundo plano
        run: |
          cd junit-rest
          mvn spring-boot:run --no-transfer-progress &
          # Esperar a que el servidor esté listo
          sleep 25
          curl --retry 10 --retry-delay 3 --retry-connrefused \
               http://localhost:8080/api/users/1 || true

      - name: Instalar Newman y reporter HTML
        run: npm install -g newman newman-reporter-htmlextra

      - name: Ejecutar colección Postman con Newman
        run: |
          newman run postman-api/coleccion_usuarios.json \
            --environment postman-api/entorno_ci.json \
            --reporters cli,htmlextra \
            --reporter-htmlextra-export postman-api/newman-report.html

      - name: Subir reporte Newman como artefacto
        uses: actions/upload-artifact@v4
        if: always()
        with:
          name: newman-report
          path: postman-api/newman-report.html

  # ── MÓDULO 3: Selenium + pytest ──────────────────────────────────────────
  selenium-tests:
    name: "Módulo 3 · Selenium (Maira González)"
    runs-on: ubuntu-latest
    needs: postman-tests  # espera a que Newman pase

    steps:
      - name: Checkout del repositorio
        uses: actions/checkout@v4

      - name: Configurar Python 3.12
        uses: actions/setup-python@v5
        with:
          python-version: '3.12'

      - name: Instalar dependencias Python
        run: pip install -r selenium-ui/requirements.txt

      - name: Instalar Google Chrome
        run: |
          sudo apt-get update
          sudo apt-get install -y google-chrome-stable

      - name: Ejecutar tests Selenium (headless)
        run: |
          pytest selenium-ui/tests/test_login.py \
            -v \
            --tb=short \
            --html=selenium-ui/pytest-report.html \
            --self-contained-html
        env:
          HEADLESS: "true"  # Chrome sin interfaz gráfica en CI

      - name: Subir reporte pytest como artefacto
        uses: actions/upload-artifact@v4
        if: always()
        with:
          name: pytest-report
          path: selenium-ui/pytest-report.html
