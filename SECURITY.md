# Política de seguridad de EasyDesk

EasyDesk es un proyecto de **código público**. El laboratorio no está aprobado para producción ni para gestionar equipos de clientes.

## Principios obligatorios
- Consentimiento **explícito y visible** del propietario del equipo antes de tomar control remoto.
- Ningún agente o sesión desatendida habilitados por defecto.
- Botón de desconexión visible; caducidad y revocación de sesiones.
- MFA para operadores, control de acceso por organización y mínimo privilegio.
- TLS válido en servicios públicos; prohibido publicar secretos, PIN, tokens o datos personales.
- No persistir contraseñas ni capturas de pantalla en logs.
- Firmas y verificación de instaladores, actualizaciones y componentes externos.
- Revisiones de dependencias, licencias upstream y auditoría antes de desplegar.

## Reporte responsable
**No publiques vulnerabilidades o credenciales en issues públicos.** Usá la función privada **Report a vulnerability** de GitHub cuando esté habilitada; si no está disponible, contactá al propietario por un canal privado antes de compartir detalles técnicos. Sin programa de recompensas anunciado.

## Alcance
Los archivos de `deploy/` son únicamente ejemplos de **laboratorio en loopback**. Ni GitHub Actions verde ni la licencia de código hacen seguro un servidor conectado a Internet.
