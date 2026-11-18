## Purpose

Permite comunicar avisos institucionales a un público (todo el colegio, una casa, los estudiantes de un profesor) sin enviar un mensaje a cada persona, con vigencia, anuncios fijados y publicación opcional en la landing.

## ADDED Requirements

### Requirement: Publicar anuncios
El sistema DEBE (MUST) permitir a los roles autorizados publicar un anuncio con título, texto, público, fecha de inicio de vigencia y fecha de fin de vigencia; la fecha de fin NO DEBE (MUST NOT) ser anterior a la de inicio. (RF-EVT-09, HU-EVT-03.1, HU-EVT-03.2)

#### Scenario: Subdirector publica para todo el colegio
- **WHEN** el Subdirector publica un anuncio para todo el colegio con vigencia hasta el viernes
- **THEN** el anuncio queda visible para todos los usuarios hasta el viernes

#### Scenario: Vigencia inválida
- **WHEN** un usuario autorizado publica un anuncio cuya fecha de fin es anterior a la de inicio
- **THEN** el sistema rechaza el formulario

#### Scenario: Anuncio sin título o sin texto
- **WHEN** un usuario autorizado envía un anuncio sin título o sin texto
- **THEN** el sistema rechaza el formulario

### Requirement: Público del anuncio según el rol
El sistema DEBE (MUST) aplicar a los anuncios la misma regla de público que a los eventos, y limitar el público por rol: `director` y `subdirector` a todo el colegio o cualquier público; `profesor` a sus estudiantes; `jefe_casa` a su casa; los demás roles solo consultan. (RF-EVT-09, §3, HU-EVT-03.2)

> **Dependencia abierta — Perfiles y permisos** (módulo 2, rama `feature/estudiantes-profesores`): "su casa" necesita la casa asignada a cada jefe de casa (DEP-EVT-01) y "sus estudiantes" necesita la relación profesor–estudiante (DEP-EVT-03). El requisito queda abierto hasta que ese módulo lo entregue.

#### Scenario: Jefe de casa publica para su casa
- **WHEN** el jefe de casa de Ravenclaw publica un anuncio para Ravenclaw
- **THEN** los estudiantes de Ravenclaw lo ven
- **AND** los estudiantes de otras casas no lo ven

#### Scenario: Profesor publica para sus estudiantes
- **WHEN** un profesor publica un anuncio para sus estudiantes
- **THEN** solo los estudiantes relacionados con ese profesor lo ven

#### Scenario: Jefe de casa intenta publicar para otra casa
- **WHEN** el jefe de casa de Ravenclaw publica un anuncio dirigido a Slytherin
- **THEN** el sistema responde 403 y el anuncio no se guarda

#### Scenario: Prefecto intenta publicar
- **WHEN** un usuario del grupo `prefecto` o `estudiante` intenta publicar un anuncio
- **THEN** el sistema responde 403

### Requirement: Anuncios vigentes en el dashboard
El sistema DEBE (MUST) mostrar en el dashboard del usuario los anuncios de su público cuya vigencia incluye el momento actual, y NO DEBE (MUST NOT) mostrar anuncios vencidos o aún no vigentes. (RF-EVT-11, HU-EVT-03.3, criterio de aceptación de EP-EVT-03)

#### Scenario: Anuncio vencido
- **WHEN** la fecha de fin de vigencia de un anuncio ya pasó
- **THEN** el anuncio deja de aparecer en el dashboard

#### Scenario: Anuncio futuro
- **WHEN** la vigencia de un anuncio aún no ha comenzado
- **THEN** el anuncio no aparece en el dashboard

### Requirement: Anuncios fijados
El sistema DEBE (MUST) permitir fijar un anuncio y DEBE (MUST) mostrar los anuncios fijados antes que los no fijados; dentro de cada grupo, del más reciente al más antiguo. (RF-EVT-10, criterio de aceptación de EP-EVT-03)

#### Scenario: Orden con anuncios fijados
- **WHEN** un usuario tiene un anuncio fijado de la semana pasada y uno no fijado de hoy
- **THEN** el dashboard muestra primero el anuncio fijado

### Requirement: Anuncios públicos para la landing
El sistema DEBE (MUST) permitir marcar un anuncio como público y DEBE (MUST) exponer a la sección de Noticias de la landing (módulo 1) únicamente los anuncios marcados como públicos y vigentes, sin requerir autenticación. (RF-EVT-12, §8, criterio de aceptación de EP-EVT-03)

#### Scenario: Anuncio no público
- **WHEN** el módulo 1 consulta los anuncios para la landing
- **THEN** el sistema no devuelve anuncios sin la marca de público

#### Scenario: Anuncio público vigente
- **WHEN** el Director marca como público un anuncio vigente
- **THEN** el anuncio queda disponible para la sección de Noticias de la landing
