# EasyDesk — Impronta EAS

**Estado: investigación y laboratorio.** EasyDesk todavía **no es un sustituto funcional de AnyDesk** ni ofrece una aplicación o instalador de control remoto para clientes.

Este repositorio público documenta un producto de asistencia remota autoalojable, con consentimiento visible en cada sesión, permisos mínimos, auditoría y protección de los equipos. Todo uso exige autorización del titular del equipo.

## Tecnología propuesta

- [MeshCentral](https://github.com/Ylianst/MeshCentral), licencia Apache-2.0, para evaluar un servidor web con agentes y control remoto.
- EasyDesk **no es una versión oficial, distribución ni fork de MeshCentral**; sus componentes externos mantienen sus avisos y licencias.
- Alternativas de uso inmediato mientras se desarrolla: [HopToDesk](https://www.hoptodesk.com/), [DWService](https://www.dwservice.net/) y [Chrome Remote Desktop](https://remotedesktop.google.com/).

## Primer laboratorio (solo local)

Requisitos: Docker y Docker Compose. **No conectar clientes ni equipos reales.**

```bash
python -m unittest discover -s tests -v
docker compose -f deploy/compose.lab.yml --profile lab up -d
```

La configuración publica el puerto únicamente en `127.0.0.1:8443`. No se ha verificado aquí una instalación funcional en Windows, la validez del certificado de laboratorio ni el arranque real de la imagen. **No abrir a Internet ni hacer port-forwarding.**

## Plan de producto

1. Evaluar servidor y agente Windows con equipos propios de QA y credenciales ficticias.
2. Diseño de sesión atendida con consentimiento, revocación y botón `Detener`.
3. Autenticación robusta y MFA para técnicos; no permitir acceso desatendido por defecto.
4. Control de pantalla/teclado y transferencia de archivos solo con aprobación.
5. Agentes e instaladores verificables, pruebas en Windows, Linux y macOS.
6. Auditoría independiente y pilotos expresamente autorizados antes de cualquier servicio público.

## Documentación

- [Arquitectura](docs/ARCHITECTURE.md)
- [Hoja de ruta](docs/ROADMAP.md)
- [Comparación de alternativas](docs/ALTERNATIVES.md)
- [Verificación de marca](docs/NAME_CHECK.md)
- [Seguridad](SECURITY.md)
- [Colaboraciones](CONTRIBUTING.md)

**Advertencia de nombre:** EasyDesk se utiliza en otros sectores; no está confirmada su disponibilidad jurídica/comercial. El código original de EasyDesk se publica bajo Apache-2.0. Un repositorio público **no autoriza publicar un servidor de administración remoto sin controles**.

Responsable del proyecto: Impronta EAS. Cambios mediante PR y revisión antes de fusionar o desplegar.
