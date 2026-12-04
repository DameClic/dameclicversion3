# Dame Clic — Sitio Web Corporativo (Versión 3)

Propuesta de rediseño web estático de alto impacto para **Dame Clic** (*Su Vínculo Digital*), agencia de marketing digital, desarrollo web, diseño gráfico e inteligencia artificial en Curridabat, San José, Costa Rica.

---

## Arquitectura y Páginas del Sitio

| Archivo | Descripción |
|---|---|
| `index.html` | Página de inicio en español: Preloader cortina, Hero Slider 3D (3 slides), Carrusel de clientes (*Avalaunch*), bloque de 9 Servicios Destacados con bandas intercaladas, Suscripción, Blog y Formulario de contacto interactivo (*Crafted NY*). |
| `en.html` | Versión en inglés de la página de inicio, sincronizada con el traductor `ES / EN`. |
| `nosotros.html` | Página *Quiénes Somos*: Hero bicolor con mockup iMac transparente y efecto parallax, métricas (*Resultados Tangibles*), Misión/Visión/Valores, 5 Pilares (*Razones para Confiar*) y ubicación con Sello PYME. |
| `about.html` | Versión en inglés de *Nosotros*. |
| `faqs.html` | Página de Preguntas Frecuentes (*FAQs*) con contenido oficial de `dameclic.com/faqs`, buscador instantáneo, filtros por tema, índice lateral sticky, acordeones con gradiente animado, 4 pilares de especialidad y Schema `FAQPage`. |
| `blog.html` | Página principal del Blog Editorial inspirada en *Culinary Culture* (Lovable): Hero fotográfico con degradado a blanco y parallax, filtro interactivo de las 4 categorías oficiales con sus colores de marca, buscador en vivo, Masonry Grid de 3 columnas con 16 entradas reales, carga progresiva y formulario de suscripción (`data-form-id="newsletter-blog"`). |
| `blog-*.html` (16 entradas) | Páginas individuales de las 16 entradas reales del blog de Dame Clic: barra superior fija de progreso de lectura en el color de categoría, Hero fotográfico con degradado a blanco, letra capital (*Drop Cap*), tablas comparativas, botones para compartir/copiar enlace, ficha de autor (*Anthony Trigueros*), bloque *Continuar Leyendo* y Schema `BlogPosting`. |
| `privacidad.html` / `politicas-de-privacidad.html` | Políticas de privacidad conforme a la Ley N.º 8968 de Costa Rica, GDPR y CCPA. |
| `404.html` | Página personalizada de error 404. |
| `robots.txt` · `sitemap.xml` · `site.webmanifest` | Archivos raíz para SEO técnico y PWA manifest. |
| `assets/css/styles.css` | Hoja de estilos personalizada (gradientes animados, bandas intercaladas, paleta por categoría, parallax, acordeones FAQs, sistema editorial Masonry del Blog *Culinary Culture*, banner de cookies opaco). |
| `assets/js/main.js` | Interactividad UI pura (Hero Slider, Mega Menú, Buscador global, traductor ES/EN, filtro de servicios con alternancia dinámica, parallax del Hero en Nosotros, acordeón + buscador de FAQs, controlador Masonry + filtro de 4 categorías + progreso de lectura del Blog, formulario interactivo y gestor de cookies). |
| `assets/images/` | Imágenes optimizadas, logotipos corporativos, Sello PYME, portafolio, fotografías editoriales del blog (`blog-*.jpg`) y mockups transparentes `.png`. |

---

## Paleta Oficial de Marca por Categoría de Servicio

| Categoría | Color | Hexadecimal | Aplicación principal |
|---|---|---|---|
| **Diseño Gráfico** | Naranja | `#ff4200` | Servicio 08 (*Diseño Gráfico*), filtro y badges de Diseño Gráfico en el Blog (3 entradas), branding y acentos visuales. |
| **Desarrollo Web** | Cyan | `#00a2df` | Servicios 02 (*Tienda en Línea*), 03 (*Páginas Web*), 09 (*Hospedaje Web*), filtro y badges de Desarrollo Web en el Blog (3 entradas). |
| **Inteligencia Artificial** | Violeta | `#bf00d1` | Servicio 05 (*SEO y GEO / Motores IA*), filtro y badges de IA en el Blog (6 entradas), pilar de innovación y gradientes hover. |
| **Marketing Digital** | Verde | `#35ca00` | Servicios 01 (*Marketing Digital*), 04 (*Google Ads*), 06 (*Redes Sociales*), 07 (*Analítica*), filtro y badges de Marketing Digital en el Blog (4 entradas). |
| **Base Corporativa** | Azul Oscuro / Blanco | `#12162a` / `#ffffff` | Fondos principales, navegación, footer y contraste editorial. |

---

## Cumplimiento Técnico (SEO, Legal y Contratos)

- **SEO & Datos Estructurados:** Meta tags completos por página, Open Graph, Twitter Cards y bloques JSON-LD (`Organization`, `ProfessionalService`, `WebSite`, `AboutPage`, `FAQPage`, `Blog`, `CollectionPage`, `BlogPosting`, `BreadcrumbList`).
- **Privacidad y Cookies:** Banner de consentimiento 100% sólido opaco (`#ffffff`), persistencia en `localStorage` (`dameclic_cookie_consent`), disparo de `CustomEvent('cookieConsentUpdated')` y control permanente para reabrir preferencias.
- **Formularios Estáticos:** `method="POST"`, `action="/api/v1/submit-form"`, `data-form-id`, campo Honeypot `_gotcha`, casilla obligatoria `privacy_consent` y nombres semánticos de campos.

---

## Registro de Cambios (Changelog)

### 2026-12-04
- **Nueva Página de Blog Editorial (`blog.html`) + 16 Entradas Individuales (`blog-*.html`) en rama `dev`:**
  - Creado el ecosistema completo del Blog inspirado en la referencia editorial *Culinary Culture* (`lovable.dev/templates/websites/blog/culinary-culture`) adaptado a la identidad visual de Dame Clic y tipografía display condensada `Bebas Neue` + `Manrope` + `DM Sans`.
  - **Filtro interactivo de 4 categorías con colores oficiales de marca:**
    - **Diseño Gráfico:** Naranja `#ff4200` (3 entradas: *Psicología del Color*, *Anatomía del QR*, *7 Tendencias de Diseño Visual e Interactivo*).
    - **Desarrollo Web:** Cyan `#00a2df` (3 entradas: *Sitio Web Obsoleto*, *Desarrollo Web basado en Arquitectura de Conversión*, *SEO Técnico*).
    - **Inteligencia Artificial:** Violeta `#bf00d1` (6 entradas: *Google Ads Power Pack 2026*, *La Nueva Era de Google Ads*, *AEO y VSO*, *La Revolución Silenciosa de Google Ads*, *¿Qué es AEO? vs SEO*, *La IA en la Web*).
    - **Marketing Digital:** Verde `#35ca00` (4 entradas: *Redes Sociales en Costa Rica*, *Optimización On-Page*, *Sin SEO tu Sitio Web No Existe*, *¿Qué es Inbound Marketing?*).
  - **Diseño de listado (`blog.html`):** Hero fotográfico con parallax y degradado inferior hacia blanco puro, buscador instantáneo, soporte de URL `?categoria=`, Masonry Grid de 3 columnas con redistribución dinámica responsiva en [`initCulinaryBlog`](assets/js/main.js), botón *Cargar más artículos* y bloque de suscripción al boletín (`data-form-id="newsletter-blog"`).
  - **Diseño de entradas individuales (`blog-*.html`):** Barra fija superior de progreso de lectura en el color oficial de su categoría, Hero fotográfico con degradado a blanco, letra capital editorial (`.culinary-dropcap`), tablas comparativas responsivas, botones para compartir en redes / copiar enlace, tarjeta de autor (*Anthony Trigueros*) y sección *Continuar Leyendo* de 3 columnas.
  - **Integración transversal y SEO:** Enlazado `blog.html` en el menú principal de todas las páginas (`index.html`, `en.html`, `nosotros.html`, `about.html`, `faqs.html`, `privacidad.html`, `politicas-de-privacidad.html`), actualizadas las 4 tarjetas destacadas del Home hacia sus entradas locales, ampliado el buscador global en `assets/js/main.js` y añadidos los 17 nuevos destinos en `sitemap.xml`.
- **Rama de Desarrollo (`dev`):**
  - Creada y publicada la rama `dev` en GitHub (`origin/dev`) para el flujo de trabajo continuo.

### 2026-12-03
- **Documentación (`README.md` y `GEMINI.md`):**
  - Estructuración completa de `README.md` con arquitectura del sitio, paleta oficial de 4 categorías, cumplimiento técnico e historial de cambios.
  - Regla permanente añadida en `GEMINI.md` para mantener `README.md` actualizado tras cada modificación del sitio web.
- **Página FAQs — Limpieza de bloque de formulario (`33a2cd2`):**
  - Eliminado el bloque de formulario `#contacto-faqs` en `faqs.html`.
  - Redirigidos todos los enlaces y CTAs de contacto en `faqs.html` hacia `index.html#contacto`.
- **Nueva Página de Preguntas Frecuentes — `faqs.html` (`884a77a`):**
  - Creada `faqs.html` con el contenido oficial de `https://dameclic.com/faqs` (5 preguntas oficiales sobre dominio web, hospedaje Red Hat Linux, diseño responsivo, tiendas online y marketing digital en 5 pasos).
  - Incorporado buscador en vivo (`#faq-live-search`), filtros por tema, índice lateral sticky con salto automático, botón *Expandir / Contraer todas*, tarjetas acordeón con gradiente animado, bloque de 4 pilares por categoría oficial y Schema.org `FAQPage`.
  - Actualizado [`initFaqAccordion`](assets/js/main.js), añadido `faqs.html` en `sitemap.xml` y actualizados los enlaces `Faqs` del menú en `index.html`, `en.html`, `nosotros.html`, `about.html`, `privacidad.html` y `politicas-de-privacidad.html`.
- **Paleta Oficial por Categoría de Servicio en Todo el Sitio (`f16e7e5`):**
  - Aplicados los colores oficiales (`#ff4200` Diseño Gráfico, `#00a2df` Desarrollo Web, `#bf00d1` Inteligencia Artificial, `#35ca00` Marketing Digital) en íconos, numeración, badges, subtítulos, checkmarks, halos de mockup, botones de acción y bordes hover de las 9 tarjetas de servicios (`index.html`, `en.html`, `assets/css/styles.css`).
  - Alineados los colores del Hero Slider, Mega Menú desktop/móvil, badges del Blog, cajitas del formulario de contacto y bloques de `nosotros.html` y `about.html`.
- **Rediseño Intercalado de "Servicios Destacados para Multiplicar sus Ventas" (`00b69ff`, `1583a95`):**
  - Reestructurado el bloque `#servicios` en `index.html` y `en.html` con bandas intercaladas servicio por servicio:
    - **Impares (01, 03, 05, 07, 09):** Fondo azul `#12162a` + tarjeta con gradiente `#010525 → #081367` y hover animado `#081465 → #bf00d1` (línea visual del bloque *Resultados Tangibles* de `nosotros.html`).
    - **Pares (02, 04, 06, 08):** Fondo blanco `#ffffff` + tarjeta `#f8fafc` con hover editorial a `#ffffff` y borde de `2px` (línea visual del bloque *Misión, Visión y Valores* de `nosotros.html`).
  - Espacio limpio para mockup en cada servicio (alternando izquierda/derecha en escritorio), ícono editorial, numeración destacada y los 3 botones (**Cotizar ahora**, **Ver más** y **WhatsApp**).
  - Alternancia dinámica en [`initServiceCategoryFilter`](assets/js/main.js) al filtrar por categoría.

### 2026-12-02
- **Hero de Nosotros con PNG Transparente y Efecto Parallax (`48dd28e`):**
  - Reemplazada la imagen Hero de `nosotros.html` por `assets/images/mockup-imac-marketing-digital.png` (`1024×960`, fondo transparente RGBA limpio).
  - Eliminada la caja/marco que rodeaba la imagen para integrarla directamente sobre la transición bicolor blanco/azul (`#ffffff` → `#12162a`) con sombra de contorno `drop-shadow`.
  - Implementado efecto parallax suave en scroll y perspectiva 3D al puntero en [`initNosotrosHeroParallax`](assets/js/main.js) con soporte para `prefers-reduced-motion`.
- **Base Versión 3 (`60c3e26`):**
  - Publicación inicial de la actualización web de Dame Clic (Home, Nosotros, versiones EN, páginas legales y activos).
