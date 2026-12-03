# Preparación del consentimiento publicitario

Fecha: 2 de diciembre de 2026. Estado: preparado para configuración, **publicidad desactivada**.

## Situación actual

- La portada conserva la metaetiqueta de editor y ads.txt; no equivalen a aprobación ni cargan anuncios.
- Ninguna página carga automáticamente el script de AdSense.
- El panel de IH permite medición opcional, apariencia y mapas cuando existen. Aceptar medición no debe conceder ad_storage, ad_user_data ni ad_personalization.
- El panel de IH no es una CMP certificada y no debe presentarse como tal.
- No se instalaron scripts de CMP ni se cambió la configuración de AdSense o GTM desde este trabajo.

## Ruta propuesta en AdSense

Usar la herramienta **Privacidad y mensajes** de Google como primera opción para preparar el mensaje de normativas europeas. Alternativamente, elegir una CMP de la lista certificada de Google. No construir un formulario propio y llamarlo certificado.

1. Abrir AdSense y comprobar en Sitios que inversioneshernandezrd.com y pub-2272005848401303 corresponden a esta cuenta. Registrar el estado real; no suponer aprobación.
2. En Privacidad y mensajes, revisar la configuración correspondiente a normativas europeas y crear el mensaje para el dominio correcto. Mantenerlo en borrador mientras se revisa.
3. Usar el nombre real Inversiones Hernández RD y la URL pública https://inversioneshernandezrd.com/privacidad.html. Revisar idioma español y los demás idiomas según el tráfico real, sin inventar territorios visitados.
4. Preparar opciones de consentir, no consentir y gestionar opciones, con lectura accesible y sin condicionar el acceso a las guías a aceptar anuncios. Revisar proveedores y finalidades seleccionados; no aprobarlos todos sin examinarlos.
5. Preparar un mecanismo accesible de reapertura y retirada de decisiones publicitarias independiente del permiso de Analytics. Usar el mecanismo documentado de la CMP elegida, no una API o identificador inventado.
6. Obtener el código real y las instrucciones de integración de esa configuración. El mecanismo de medición actual no debe autorizar publicidad ni sustituir el resultado de la CMP.
7. Antes de publicar, integrar y probar en un entorno de revisión la CMP y el mecanismo publicitario elegido. No autorizar anuncios personalizados sin las señales válidas de la CMP en los territorios correspondientes. Decidir y documentar el comportamiento ante rechazo o falta de señal con arreglo a la configuración real y las políticas de Google.
8. Actualizar privacidad y cookies con los proveedores, finalidades, almacenamiento y plazos efectivamente observados. Mantener coherencia con Criterios editoriales.
9. Publicar únicamente con autorización expresa del titular, después de las pruebas. Activar publicidad es una decisión separada de corregir las guías.

Google exige una CMP certificada e integrada con el TCF al servir anuncios personalizados a visitantes del EEE, Reino Unido y Suiza. El tratamiento de otros territorios y modalidades debe revisarse según el tráfico y las opciones reales; no se afirma una certificación jurídica global.

## Matriz de pruebas antes de la activación

| Escenario | Resultado a verificar |
|---|---|
| Versión actual, sin elección | Ninguna solicitud a AdSense; GTM bloqueado hasta aceptar medición. |
| Aceptar solo medición | GTM puede cargarse; el permiso no concede consentimiento publicitario ni activa AdSense. |
| CMP futura sin decisión válida | Bloqueo de anuncios personalizados conforme al territorio y la CMP; revisar que no haya una carga publicitaria alternativa por GTM. |
| Rechazo publicitario | Se aplica la opción de rechazo real y se mantiene el acceso al contenido. Comprobar red y almacenamiento según el modo elegido. |
| Aceptación publicitaria | Solo proveedores y finalidades autorizados; sin expedientes, cédulas, ingresos, deudas, atrasos ni datos personales en eventos o URL. |
| Retirada y nueva visita | La decisión se conserva o revoca correctamente; no se reutiliza un permiso anterior inválido. |
| Consentimiento vencido o inválido | Se vuelve a solicitar cuando corresponda y no se presume aceptación. |
| Móvil y teclado | Opciones legibles, foco accesible y controles que no tapen la navegación. |
| Fallo de CMP o JavaScript | No se habilita publicidad personalizada por ausencia de respuesta; verificar el comportamiento documentado del proveedor. |

## Información y acceso pendientes

Hace falta acceso autorizado a Privacidad y mensajes de la cuenta de AdSense o que el titular prepare el borrador allí. No se necesitan contraseñas en el chat. Hace falta revisar también el contenedor publicado de GTM para descartar etiquetas publicitarias añadidas fuera del repositorio.

## Fuentes oficiales

- https://support.google.com/adsense/answer/13554116?hl=es
- https://support.google.com/adsense/answer/10924669?hl=es
- https://support.google.com/adsense/answer/12169212?hl=es

Revisar los avisos legales con abogado o gestoría. Este documento no activa anuncios ni declara el cumplimiento integral de la web.
