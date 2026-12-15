# Arquitectura propuesta de EasyDesk

> **Propuesta, no implementación lista para clientes.**

## Componentes

1. **Consola web EasyDesk:** identidad y MFA de técnicos, lista de sesiones y consentimiento.
2. **Servidor de asistencia:** evaluación de MeshCentral como servicio independiente; sólo loopback en QA.
3. **Agente Windows:** instalado por el propietario y con interfaz visible; ninguna operación sin permiso.
4. **Control de sesión:** consentimiento, expiración, revocación y desconexión inmediata.
5. **Auditoría mínima:** quién inició/aceptó la sesión, equipo autorizado, horas y eventos sin contraseñas.

## Fronteras de seguridad

- Un visitante del portal nunca debe derivar capacidades de administración sin identidad verificada.
- No usar identidades Odoo ni secretos de sistemas internos para este proyecto.
- El consentimiento de pantalla es distinto del consentimiento de transferencia de archivos.
- Separar infraestructura pública del servidor de Odoo y de bases empresariales de Impronta.
- No exponer RDP/VNC, paneles de administración ni puertos de laboratorio a Internet.
- El acceso desatendido requiere diseño y aprobación independientes, y permanece desactivado en el MVP.

## Atribuciones

MeshCentral pertenece a sus autores. EasyDesk no afirma afiliación con ese proyecto ni licencia el código upstream como propio.
