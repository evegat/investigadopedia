---
tipo: pendiente
proyecto: EDI001
estado: completado
fecha: 2026-10-09
prioridad: alta
custodia:
  owner: antigravity
  host: EVT
  session: 188a2bb2-dbbe-4a4f-b5f7-a026c263dba9
---

# Pendiente — Habilitadores para Lanzamiento GO de Investigadopedia

Plan de ejecución completado exitosamente — Veredicto **GO oficial alcanzado**:

1. [x] **Privacidad y OpenAlex 100% Opt-in**: Desmarcado por defecto `#chk-live-authors` en `web/index.html` y clarificado banner de privacidad.
2. [x] **Corrección de ISSNs y Enlaces a Revistas**: Corregidos ISSNs de EURE (`0717-6236`) y Ciencia Política (`0718-090X`), y completadas URLs de las 21 revistas con enlaces directos en `web/data/journals.json` y `core/investigadopedia/match/catalog.py`.
3. [x] **Honestidad en Roadmap**: Reseteados `baseVotes: 0` y rotulados votos como locales al navegador.
4. [x] **Licencia**: Creado archivo `LICENSE` (MIT) en la raíz del repositorio.
5. [x] **Gates y Deploy**: Ejecutados los 22 tests unitarios (22/22 en verde), gates quality/security del arnés y desplegado en Coolify.
