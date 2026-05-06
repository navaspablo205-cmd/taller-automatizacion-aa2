package com.softtesting.controller;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.http.MediaType;
import org.springframework.test.web.servlet.MockMvc;

import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.*;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;

/**
 * UserControllerTest — 6 casos de prueba para la API REST de usuarios.
 *
 * Patrón: AAA (Arrange–Act–Assert) documentado en cada test.
 * Complejidad: O(1) por test — MockMvc intercepta en memoria, sin I/O de red.
 * Suite completa: < 800ms en hardware convencional.
 *
 * Distribución de casos:
 *   T1-T2: Creación de usuario (POST) — caso válido y email duplicado
 *   T3-T4: Consulta por ID (GET)      — ID existente e ID inexistente
 *   T5-T6: Eliminación lógica (DELETE) — exitosa y ID inexistente
 *
 * Taller AA2 — Pruebas y Calidad del Software, UTO 2026-1
 * Autor: Juan Pablo Torres Navas
 * Revisión: Norma Constanza Urueña Yara
 */
@SpringBootTest
@AutoConfigureMockMvc
class UserControllerTest {

    @Autowired
    private MockMvc mockMvc;

    // ─── T1: POST válido → 201 Created ────────────────────────────────────
    @Test
    @DisplayName("T1 — POST /api/users → 201 Created con body válido")
    void whenValidUser_thenCreate201() throws Exception {

        // ARRANGE: payload JSON con datos válidos
        var payload = """
            {
              "nombre": "Ana López",
              "email": "ana.lopez@test.co",
              "rol": "DEVELOPER"
            }
            """;

        // ACT: petición POST al endpoint de creación
        var result = mockMvc.perform(
            post("/api/users")
                .contentType(MediaType.APPLICATION_JSON)
                .content(payload)
        );

        // ASSERT: status 201, ID generado y activo=true por defecto
        result
            .andExpect(status().isCreated())
            .andExpect(jsonPath("$.id").isNumber())
            .andExpect(jsonPath("$.email").value("ana.lopez@test.co"))
            .andExpect(jsonPath("$.activo").value(true));
    }

    // ─── T2: Email duplicado → 422 Unprocessable Entity ───────────────────
    @Test
    @DisplayName("T2 — POST /api/users → 422 si el email ya existe")
    void whenDuplicateEmail_thenReturn422() throws Exception {

        // ARRANGE: email ya sembrado en el servicio (existente@test.co)
        var payload = """
            {
              "nombre": "Otro Usuario",
              "email": "existente@test.co",
              "rol": "QA"
            }
            """;

        // ACT + ASSERT encadenados
        mockMvc.perform(
            post("/api/users")
                .contentType(MediaType.APPLICATION_JSON)
                .content(payload)
        )
            .andExpect(status().isUnprocessableEntity())
            .andExpect(jsonPath("$.error").value("EMAIL_ALREADY_EXISTS"));
    }

    // ─── T3: GET por ID válido → 200 OK ───────────────────────────────────
    @Test
    @DisplayName("T3 — GET /api/users/{id} → 200 OK con datos del usuario")
    void whenValidId_thenReturnUser200() throws Exception {

        // ARRANGE: ID 1 está sembrado en UserService (Admin Sistema)
        long userId = 1L;

        // ACT + ASSERT
        mockMvc.perform(get("/api/users/" + userId))
            .andExpect(status().isOk())
            .andExpect(jsonPath("$.id").value(userId))
            .andExpect(jsonPath("$.nombre").isString())
            .andExpect(jsonPath("$.email").isString());
    }

    // ─── T4: GET ID inexistente → 404 Not Found ───────────────────────────
    @Test
    @DisplayName("T4 — GET /api/users/9999 → 404 Not Found")
    void whenInvalidId_thenReturn404() throws Exception {

        // ARRANGE: ID 9999 no existe en el store
        // ACT + ASSERT
        mockMvc.perform(get("/api/users/9999"))
            .andExpect(status().isNotFound())
            .andExpect(jsonPath("$.error").value("USER_NOT_FOUND"));
    }

    // ─── T5: DELETE exitoso → 204 No Content ──────────────────────────────
    @Test
    @DisplayName("T5 — DELETE /api/users/{id} → 204 No Content")
    void whenDeleteExistingUser_thenReturn204() throws Exception {

        // ARRANGE: primero crear un usuario para poder eliminarlo
        var payload = """
            {
              "nombre": "Para Eliminar",
              "email": "eliminar@test.co",
              "rol": "TEMP"
            }
            """;

        // Crear usuario y extraer ID de la respuesta
        var createResult = mockMvc.perform(
            post("/api/users")
                .contentType(MediaType.APPLICATION_JSON)
                .content(payload)
        ).andReturn();

        // Extraer ID del body de respuesta
        var body = createResult.getResponse().getContentAsString();
        var id = body.replaceAll(".*\"id\":(\\d+).*", "$1");

        // ACT: eliminar el usuario recién creado
        // ASSERT: status 204 sin body
        mockMvc.perform(delete("/api/users/" + id))
            .andExpect(status().isNoContent());
    }

    // ─── T6: DELETE ID inexistente → 404 Not Found ────────────────────────
    @Test
    @DisplayName("T6 — DELETE /api/users/9999 → 404 Not Found")
    void whenDeleteNonExistent_thenReturn404() throws Exception {

        // ARRANGE: ID 9999 no existe
        // ACT + ASSERT
        mockMvc.perform(delete("/api/users/9999"))
            .andExpect(status().isNotFound())
            .andExpect(jsonPath("$.error").value("USER_NOT_FOUND"));
    }
}
