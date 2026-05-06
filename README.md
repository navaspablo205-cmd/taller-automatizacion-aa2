# 🧪 Taller Grupal AA2 — Automatización de Pruebas

**Asignatura:** Pruebas y Calidad del Software — Unidad 2  
**Institución:** Tecnológica del Oriente — Séptimo Semestre 2026-1  
**Rúbrica:** RAA2_U2_Prueba_calidad_software  
**Docente:** Carlos Carrascal Avendaño

---

## 👥 Integrantes y roles

| Integrante | Rol | Módulo |
|---|---|---|
| Juan Pablo Torres Navas | Desarrollador pruebas REST | `junit-rest/` |
| Norma Constanza Urueña Yara | Líder de documentación | Revisión general |
| Yina Paola Serrato Castillo | QA de APIs | `postman-api/` |
| Maira Alejandra González Urueña | Automatización UI | `selenium-ui/` |

---

## 🗂️ Estructura del repositorio

```
taller-automatizacion-aa2/
├── junit-rest/                    # Módulo 1: JUnit 5 + Spring Boot
│   ├── src/
│   │   ├── main/java/com/softtesting/
│   │   │   ├── controller/UserController.java
│   │   │   ├── model/User.java
│   │   │   └── service/UserService.java
│   │   └── test/java/com/softtesting/controller/
│   │       └── UserControllerTest.java   ← 6 casos de prueba
│   └── pom.xml
├── postman-api/                   # Módulo 2: Postman + Newman
│   ├── coleccion_usuarios.json    ← colección exportada
│   ├── entorno_local.json         ← variables de entorno
│   └── entorno_ci.json            ← variables para CI/CD
├── selenium-ui/                   # Módulo 3: Python + Selenium
│   ├── conftest.py                ← fixture del driver
│   ├── pages/
│   │   └── login_page.py          ← Page Object Model
│   ├── tests/
│   │   └── test_login.py          ← 5 casos de prueba
│   └── requirements.txt
├── .github/
│   └── workflows/
│       └── qa-suite.yml           ← pipeline CI/CD
├── evidencias/                    ← capturas de ejecución
│   └── README.md
└── README.md                      ← este archivo
```

---

## ⚙️ Stack tecnológico

| Capa | Herramienta | Versión |
|---|---|---|
| REST / Unitaria | JUnit 5 + Spring Boot | 3.2.x / JUnit 5.10 |
| API Contract | Postman + Newman | v11 / Newman 6.x |
| UI / End-to-End | Selenium WebDriver + pytest | 4.18 / 8.1 |
| Build | Maven | 3.9.6 |
| Runtime Java | OpenJDK 17 LTS | 17.0.11 |
| Runtime Python | Python | 3.12.2 |
| Navegador | Google Chrome + ChromeDriver | 124 |

---

## 🚀 Cómo ejecutar

### Módulo 1 — JUnit 5

```bash
cd junit-rest
mvn test -Dtest=UserControllerTest
# Resultado esperado: BUILD SUCCESS, 6 tests passed
```

### Módulo 2 — Postman + Newman

```bash
# Instalar Newman
npm install -g newman newman-reporter-htmlextra

# Ejecutar colección
cd postman-api
newman run coleccion_usuarios.json \
  --environment entorno_local.json \
  --reporters htmlextra \
  --reporter-htmlextra-export newman-report.html

# Resultado esperado: 5 requests, 7 assertions, 0 failed
```

### Módulo 3 — Selenium + pytest

```bash
# Instalar dependencias
cd selenium-ui
pip install -r requirements.txt

# Ejecutar tests
pytest tests/test_login.py -v --tb=short

# Resultado esperado: 5 passed in ~14s
```

---

## 📊 Métricas de la suite completa

| Módulo | Tests | Assertions | Tiempo | Cobertura |
|---|---|---|---|---|
| JUnit 5 + MockMvc | 6 | 18 | < 800 ms | 86% (JaCoCo) |
| Postman + Newman | 5 | 7 | ~360 ms | Contrato HTTP completo |
| Selenium + pytest | 5 | 5 | ~14 s | 5 flujos UI |
| **TOTAL** | **16** | **30** | **~16 s** | **Multi-capa** |

---

## 🔄 Pipeline CI/CD

El archivo `.github/workflows/qa-suite.yml` ejecuta los tres módulos automáticamente en cada push a `main`. El orden es secuencial: JUnit → Newman → Selenium. Si cualquier módulo falla, el pipeline se detiene.

```
Push → main
  └─ junit-tests   (OpenJDK 17 + Maven)
      └─ postman-tests  (Node.js + Newman)
          └─ selenium-tests  (Python + Chrome headless)
```

---

## 🐛 Problemas encontrados durante el desarrollo

| Problema | Causa | Solución |
|---|---|---|
| `session not created` en Selenium | Chrome 124 vs ChromeDriver 123 | `webdriver-manager` descarga versión compatible |
| `UnsupportedClassVersionError` | Java 21 vs Java 17 en pom.xml | Estandarizar en Java 17 LTS |
| Timeout en elementos de UI | Carga lenta del DOM | `implicitly_wait` de 10 → 15s |
| Newman no reconoce `{{base_url}}` | Entorno no exportado correctamente | Exportar entorno habilitado desde Postman |

---

## 📚 Referencias

- Beck, K. (2002). *Test-Driven Development: By Example*. Addison-Wesley.
- Cohn, M. (2010). *Succeeding with Agile*. Addison-Wesley.
- Humble, J. & Farley, D. (2010). *Continuous Delivery*. Addison-Wesley.
- Huggins et al. (2013). *WebDriver W3C Specification*. W3C.
- Meszaros, G. (2007). *xUnit Test Patterns*. Addison-Wesley.
- OWASP (2021). *Top 10:2021 — A03 Injection*. https://owasp.org/Top10/

---

*Universidad Tecnológica del Oriente · Pruebas y Calidad del Software · 2026-1*
