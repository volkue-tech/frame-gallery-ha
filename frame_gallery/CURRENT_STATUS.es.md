# Archivo · hasta b19 · Frame Gallery — Obra actual

> **Último envío** — La vista previa, el título y el artista corresponden al último envío correcto. No siguen la presentación del televisor. Si tu script ya usa `hassio.app_stdin`, deja activado `background_mode`. La aplicación esperará una orden de envío. La antigua tarjeta en directo queda en pausa. Para instalaciones nuevas, sigue la guía estándar.
>
> [Instalación](SETUP.es.md)

<details>
<summary>Archivo · hasta b19</summary>

**0.1.0b19 — confirmación opcional de obras sin cambios (D-247/D-250/D-252).** NUEVO: `confirm_current_artwork`, experimental y desactivado por defecto; requiere segundo plano y la entidad Samsung existente `resume_state_entity`. Solo una sesión Art verificada y autorizada por separado puede confirmar modo/ID en la MISMA conexión, como máximo cuatro GET por minuto. Sin conexión nueva, permiso de inicio/recuperación, órdenes de imagen/encendido/modo ni reintentos ciegos. Las lecturas válidas conservan artista/título/vista previa aún recientes. Apagado/menú/reposo, datos HA/pruebas/reloj obsoletos o fallos cierran la sesión. Sigue el límite de ocho horas; tras desconexión hace falta otra autorización independiente. Antiguo `current_state_refresh` y consulta inicial siguen suspendidos. `standby_resume` b18 sigue separado/desactivado: observar 30 s apagado y 10 s encendido reciente estable, máximo seis intentos/hora separados 60 s. Las lecturas pueden afectar firmware o reposo; no hay garantía de no despertar. Tarjetas/scripts/datos/permisos compatibles. [Pruebas y límites b19](https://github.com/volkue-tech/frame-gallery-ha/blob/main/BETA19_VALIDATION.md).

[English](CURRENT_STATUS.md) | [Deutsch](CURRENT_STATUS.de.md) | [Français](CURRENT_STATUS.fr.md) | Español | [Italiano](CURRENT_STATUS.it.md)

```yaml
type: markdown
title: Frame Gallery — Obra actual
content: >-
  {% set item = states.sensor.frame_gallery_current_artwork %}
  {% set camera_entity = 'camera.frame_gallery_current' %}
  {% set messages = {
      'safety_hold': "Recuperación automática no autorizada. Los ajustes antiguos no la activan.",
      'configuration_required': "Falta la entidad de estado Samsung; recuperación automática desactivada.",
      'waiting_for_standby': "Esperando un ciclo de espera/despertar completo; el inicio no consulta al TV.",
      'standby': "HA indica TV apagado. Lectura en pausa; no se envía orden de encendido.",
      'wake_settling': "Despertar detectado; esperando estado HA estable antes de leer.",
      'wake_revalidation': "Comprobación única autorizada tras despertar en curso.",
      'ha_state_unavailable': "Estado HA ausente, inválido o interrumpido. Hace falta un ciclo nuevo completo.",
      'rate_limited': "Límite de intentos alcanzado. Sin reintento diferido; hace falta un ciclo nuevo.",
      'budget_unavailable': "Recuperación bloqueada: presupuesto guardado no se puede leer/escribir con seguridad.",
      'tv_authorization': "Autorización TV rechazada. Sin reintentos automáticos; revise el acceso al TV.",
      'association_required': "Falló la validación local del TV o la asociación. No se inició conexión de recuperación.",
      'connection_failed': "Sesión de lectura fallida o desconectada. Sin reintentos ciegos.",
      'session_failed': "Sesión rechazada o incorrecta. Metadatos actuales ocultos.",
      'service_stopped': "Frame Gallery se detuvo; sin confirmación TV actual.",
      'proof_expired': "La prueba de imagen caducó. Esperando una prueba nueva válida.",
      'waiting_for_event': "Imagen actual sin confirmar. Esperando eventos pasivos completos de la presentación; no hay consulta al TV."
  } %}
  {% if item is not defined or item is none %}
  No hay información actual disponible.
  {% else %}
  {% set age = as_timestamp(now()) - as_timestamp(item.last_reported, 0) %}
  {% set reason = item.attributes.get('status_reason', '') %}
  {% if item.state == 'artwork' and age >= 0 and age <
      (900 if item.attributes.get('confirmation_method') == 'slideshow_events' else 90) %}
  {% set picture = state_attr(camera_entity, 'entity_picture') %}
  {% if item.attributes.get('preview_available', false) and
      states(camera_entity) not in ['unknown', 'unavailable'] and
      state_attr(camera_entity, 'file_path') == '/media/frame_gallery/preview/current.jpg' and
      picture is string and picture %}
  <img src="{{ picture | e }}{{ '&' if '?' in picture else '?' }}fg={{ item.attributes.get('preview_sha256', '') | e }}" style="max-width:100%;border-radius:12px" />

  {% endif %}
  **{{ item.attributes.get('display_title', '') }}**

  {{ item.attributes.get('display_artist', '') }}

  {{ item.attributes.get('display_source', '') }}

  Última confirmación: {{ as_local(item.last_reported).strftime('%H:%M:%S') }}
  {% elif item.state == 'artwork' %}
  La última confirmación ha caducado. No se muestra un artista actual.
  {% elif reason in messages %}
  {{ messages[reason] }}
  {% elif item.state == 'checking' %}
  Comprobando modo Arte e imagen; aún sin confirmar.
  {% elif item.state == 'unidentified' %}
  No hay asociación guardada para la obra observada.
  {% elif item.state == 'tv_in_use' %}
  Modo Arte no confirmado: programa TV o menú de obras.
  {% elif item.state == 'not_authorized' %}
  {{ messages['tv_authorization'] }}
  {% elif item.state == 'unavailable' %}
  Sesión de lectura no disponible o finalizada; causa sin confirmar.
  {% elif item.state == 'validation_required' %}
  Sin prueba actual del TV. Las asociaciones guardadas no son confirmación en directo.
  {% else %}
  Sincronización en pausa; esta versión no indica la causa exacta. Esto no demuestra un fallo de red del TV.
  {% endif %}
  {% endif %}
```

</details>
