# Preparación del consentimiento publicitario

Fecha: 2 de diciembre de 2026. Estado: mensaje europeo guardado en AdSense como **borrador no publicado**; publicidad desactivada en el código de la web.

## Situación actual

- La portada conserva la metaetiqueta de editor y ads.txt; no equivalen a aprobación ni cargan anuncios.
- Ninguna página carga automáticamente el script de AdSense.
- El panel de IH permite medición opcional, apariencia y mapas cuando existen. Aceptar medición no debe conceder ad_storage, ad_user_data ni ad_personalization.
- El panel de IH no es una CMP certificada y no debe presentarse como tal.
- No se instalaron scripts de CMP ni se activaron anuncios. En AdSense se añadió el nombre del sitio y el enlace de privacidad y se guardó el mensaje europeo como borrador. No se modificaron los ajustes globales de socios o finalidades ni el contenedor GTM.

## Borrador ya preparado en AdSense

Nombre: IH — Consentimiento europeo — Borrador. Sitio: inversioneshernandezrd.com. Nombre visible: Inversiones Hernández RD. Política: https://inversioneshernandezrd.com/privacidad.html. Idioma principal español; inglés adicional. Opciones de consentir, no consentir, gestionar y cerrar sin consentir; rechazo habilitado en todas las regiones del mensaje. Optimización automática del mensaje desactivada. Sin logotipo de cabecera por ahora; se muestra el nombre del sitio. Estado observado: Borrador, interruptor Publicar desactivado y cero mensajes mostrados.

Los ajustes de cuenta mantienen 198 socios publicitarios de uso frecuente incluidos automáticamente, cobertura de mensajes activada, controles de interés legítimo habilitados por defecto y modo de consentimiento publicitario desactivado. No se cambiaron esos ajustes globales; su revisión sigue pendiente. El borrador no equivale a una integración probada ni a una aprobación legal.

## Trabajo restante en AdSense

1. Revisar socios publicitarios y finalidades de la cuenta; no tratar los 198 socios incluidos automáticamente como aprobados por el titular o revisados individualmente.
2. Revisar el interés legítimo, los mensajes alternativos y el modo de consentimiento. No cambiar los ajustes globales sin evaluar su efecto sobre todas las propiedades de la cuenta.
3. Revisar las etiquetas publicadas de GTM-W37WQ2SD cuando esté disponible la cuenta administradora. Evitar que GTM cargue anuncios por una vía distinta de la integración prevista.
4. Preparar el mecanismo accesible de reapertura y retirada de decisiones publicitarias usando la API documentada de la CMP elegida. Mantenerlo independiente del permiso actual de Analytics.
5. Obtener el código real y las instrucciones de integración de la configuración. Probarlo en un entorno de revisión; no habilitar publicidad personalizada sin las señales válidas de la CMP en los territorios correspondientes.
6. Actualizar privacidad y cookies con los proveedores, finalidades, almacenamiento y plazos realmente observados. Mantener coherencia con Criterios editoriales.
7. Completar la matriz de pruebas, revisar las ubicaciones de anuncios y publicar únicamente con autorización expresa. Activar publicidad es una decisión separada de corregir las guías.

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

Ya se accedió a Privacidad y mensajería y se guardó el borrador. Falta revisar el contenedor publicado GTM-W37WQ2SD: la cuenta gestion@inversioneshernandezrd.com no muestra contenedores en Tag Manager. Se solicitó al titular identificar la cuenta administradora o la persona responsable. No se necesitan contraseñas en el chat ni se ampliaron permisos. La aprobación humana de las guías y la procedencia del material siguen pendientes de confirmación.

## Fuentes oficiales

- https://support.google.com/adsense/answer/13554116?hl=es
- https://support.google.com/adsense/answer/10924669?hl=es
- https://support.google.com/adsense/answer/12169212?hl=es

Revisar los avisos legales con abogado o gestoría. Este documento no activa anuncios ni declara el cumplimiento integral de la web.
