
(async () => {
  const root = document.querySelector("[data-card-root]");
  if (!root) return;

  // ==========================================
  // 1. FUNCIONES GENERALES
  // ==========================================

  const esc = value =>
    String(value ?? "").replace(/[&<>"']/g, char => ({
      "&": "&amp;",
      "<": "&lt;",
      ">": "&gt;",
      '"': "&quot;",
      "'": "&#39;"
    }[char]));

  const clean = value => String(value ?? "").trim();

  const phoneDigits = value =>
    String(value ?? "").replace(/\D/g, "");

  const safeUrl = value => {
    try {
      const url = new URL(value, location.href);

      return ["http:", "https:", "mailto:", "tel:"]
        .includes(url.protocol) ? url.href : "";
    } catch {
      return "";
    }
  };

  // ==========================================
  // 2. ICONOS SVG
  // ==========================================

  const icons = {
    linkedin: '<path d="M20.45 20.45h-3.56v-5.57c0-1.33-.03-3.04-1.85-3.04-1.85 0-2.13 1.44-2.13 2.94v5.67H9.35V9h3.42v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.26 2.37 4.26 5.46zM5.34 7.43a2.06 2.06 0 1 1 0-4.12 2.06 2.06 0 0 1 0 4.12zM7.12 20.45H3.56V9h3.56z"/>',

    whatsapp: '<path d="M12 2a9.8 9.8 0 0 0-8.43 14.8L2.3 22l5.35-1.4A10 10 0 1 0 12 2zm0 17.9a8 8 0 0 1-4.08-1.12l-.29-.17-3.18.83.85-3.1-.19-.31A7.9 7.9 0 1 1 12 19.9zm4.35-5.93c-.24-.12-1.43-.7-1.65-.78-.22-.08-.38-.12-.54.12-.16.24-.62.78-.76.94-.14.16-.28.18-.52.06-.24-.12-1.02-.38-1.94-1.2-.72-.64-1.2-1.43-1.34-1.67-.14-.24-.02-.37.1-.49.1-.1.24-.28.36-.42.12-.14.16-.24.24-.4.08-.16.04-.3-.02-.42-.06-.12-.54-1.3-.74-1.78-.2-.47-.4-.4-.54-.4h-.46c-.16 0-.42.06-.64.3-.22.24-.84.82-.84 2s.86 2.32.98 2.48c.12.16 1.7 2.6 4.12 3.64.58.25 1.03.4 1.38.51.58.18 1.1.15 1.51.09.46-.07 1.43-.58 1.63-1.14.2-.56.2-1.04.14-1.14-.06-.1-.22-.16-.46-.28z"/>',

    instagram: '<rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2.2"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2.2"/><circle cx="17.5" cy="6.5" r="1.3"/>',

    facebook: '<path d="M13.5 21v-8h2.7l.4-3.1h-3.1v-2c0-.9.3-1.5 1.6-1.5h1.6V3.6c-.3 0-1.3-.1-2.4-.1-2.4 0-4 1.5-4 4.1v2.3H7.6V13h2.7v8z"/>',

    tiktok: '<path d="M19.6 7.2a5.9 5.9 0 0 1-3.6-1.2v8.1a6.1 6.1 0 1 1-6.1-6.1c.4 0 .8 0 1.2.1v3.4a2.8 2.8 0 1 0 1.6 2.6V2h3.4c.1 2.1 1.6 3.8 3.5 4.1z"/>',

    x: '<path d="M18.9 2H22l-6.8 7.8L23.2 22h-6.3l-4.9-7.4L5.6 22H2.4l7.3-8.4L1.9 2h6.4l4.4 6.9zM17.8 20h1.7L7.4 3.9H5.6z"/>',

    youtube: '<path d="M23 7a3 3 0 0 0-2.1-2.1C19 4.4 12 4.4 12 4.4s-7 0-8.9.5A3 3 0 0 0 1 7a31 31 0 0 0-.5 5 31 31 0 0 0 .5 5 3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5A3 3 0 0 0 23 17a31 31 0 0 0 .5-5 31 31 0 0 0-.5-5zM9.7 15.5v-7l6 3.5z"/>',

    flickr: '<circle cx="7" cy="12" r="4.5"/><circle cx="17" cy="12" r="4.5"/>',

    email: '<rect x="2" y="4" width="20" height="16" rx="2" fill="none" stroke="currentColor" stroke-width="2"/><path d="m3 6 9 7 9-7" fill="none" stroke="currentColor" stroke-width="2"/>',

    phone: '<path d="M6.6 2.8 9.2 2a1.7 1.7 0 0 1 2 1l1.1 3a1.7 1.7 0 0 1-.5 1.9L10 9.5a14.2 14.2 0 0 0 4.5 4.5l1.6-1.8a1.7 1.7 0 0 1 1.9-.5l3 1.1a1.7 1.7 0 0 1 1 2l-.8 2.6a2.7 2.7 0 0 1-2.7 1.9A16.5 16.5 0 0 1 3 5.5a2.7 2.7 0 0 1 1.9-2.7z"/>',

    globe: '<circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="2"/><ellipse cx="12" cy="12" rx="4.5" ry="10" fill="none" stroke="currentColor" stroke-width="2"/><path d="M2 12h20" fill="none" stroke="currentColor" stroke-width="2"/>'
  };

  const svg = name =>
    `<svg viewBox="0 0 24 24" aria-hidden="true">${icons[name] || ""}</svg>`;

  const socialAliases = {
    "linkedin": "linkedin",
    "instagram": "instagram",
    "facebook": "facebook",
    "tiktok": "tiktok",
    "tik tok": "tiktok",
    "x": "x",
    "twitter": "x",
    "youtube": "youtube",
    "you tube": "youtube",
    "flickr": "flickr"
  };

  // ==========================================
  // 3. CARGA DE INFORMACIÓN
  // ==========================================

  try {
  const response = await fetch("datos.json?v=" + Date.now(), {
  cache: "no-store"
});
    if (!response.ok) {
      throw new Error("No se pudo cargar datos.json");
    }

    const d = await response.json();

    const themes = [
      "ejecutivo",
      "corporativo",
      "creativo",
      "comercial"
    ];

    const requestedTheme = new URLSearchParams(location.search).get("tema");

    const activeTheme = themes.includes(requestedTheme)
      ? requestedTheme
      : (themes.includes(d.tema) ? d.tema : "ejecutivo");

    document.body.classList.add(
      "card-page",
      "tema-" + activeTheme
    );

    // ==========================================
    // 4. REDES SOCIALES
    // ==========================================

    const redes = Array.isArray(d.redes) ? d.redes : [];

    const socials = redes
      .filter(item => clean(item.nombre) && safeUrl(item.url))
      .map(item => {
        const nombre = clean(item.nombre);
        const key = socialAliases[nombre.toLowerCase()];
        const icon = key && icons[key]
          ? svg(key)
          : esc(item.icono || nombre);

        return `
          <a class="channel-link"
             href="${esc(safeUrl(item.url))}"
             target="_blank"
             rel="noopener noreferrer">

            <span class="channel-icon">${icon}</span>
            <span class="channel-name">${esc(nombre)}</span>

          </a>
        `;
      })
      .join("");

    // ==========================================
    // 5. SITIO WEB
    // ==========================================

    const websiteRaw = clean(d.sitio_web);
    const websiteHref = safeUrl(websiteRaw);

    const website = /^https?:\/\//i.test(websiteRaw) && websiteHref
      ? `
        <a class="channel-link"
           href="${esc(websiteHref)}"
           target="_blank"
           rel="noopener noreferrer">

          <span class="channel-icon">${svg("globe")}</span>
          <span class="channel-name">Web</span>

        </a>
      `
      : "";

    // ==========================================
    // 6. WHATSAPP
    // ==========================================

    const whatsappDigits = phoneDigits(d.contacto?.whatsapp);

    const whatsappNumber = whatsappDigits
      ? (whatsappDigits.startsWith("51")
          ? whatsappDigits
          : "51" + whatsappDigits)
      : "";

    const whatsapp = whatsappNumber
      ? `
        <a class="channel-link"
           href="https://wa.me/${esc(whatsappNumber)}"
           target="_blank"
           rel="noopener noreferrer">

          <span class="channel-icon">${svg("whatsapp")}</span>
          <span class="channel-name">WhatsApp</span>

        </a>
      `
      : "";

    // ==========================================
    // 7. TELÉFONO
    // ==========================================

    const phoneRaw = clean(d.contacto?.telefono);
    const phoneNumber = phoneDigits(phoneRaw);

    let internationalPhone = "";

    if (phoneNumber) {
      if (phoneNumber.startsWith("51")) {
        internationalPhone = phoneNumber;
      } else if (phoneNumber.startsWith("0")) {
        internationalPhone = "51" + phoneNumber.substring(1);
      } else {
        internationalPhone = "51" + phoneNumber;
      }
    }

    const phoneLink = internationalPhone
      ? `
        <a class="channel-link"
           href="tel:+${esc(internationalPhone)}">

          <span class="channel-icon">${svg("phone")}</span>
          <span class="channel-name">Llamar</span>

        </a>
      `
      : "";

    // ==========================================
    // 8. CORREO ELECTRÓNICO
    // ==========================================

    const emailAddress = clean(d.contacto?.correo);

    const email = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(emailAddress)
      ? `
        <a class="channel-link"
           href="mailto:${esc(emailAddress)}">

          <span class="channel-icon">${svg("email")}</span>
          <span class="channel-name">Correo</span>

        </a>
      `
      : "";

    // ==========================================
    // 9. DESCRIPCIÓN PROFESIONAL
    // ==========================================

    const descripcionTexto = clean(d.descripcion);

    const descriptionBox = descripcionTexto
      ? `
        <div class="description-box">
          <p>${esc(descripcionTexto)}</p>
        </div>
      `
      : "";

    // ==========================================
    // 10. BOTÓN GUARDAR CONTACTO
    // ==========================================

    const saveContact = `
      <section class="contact-save-section">

        <h2 class="section-title">
          Contacto
        </h2>

        <div class="action-list">

          <a class="action-button"
             href="#"
             data-save-contact>

            Guardar contacto

          </a>

        </div>

      </section>
    `;

    // ==========================================
    // 11. ORGANIZACIÓN DE LOS CANALES
    // ==========================================

    const channels = [
      socials,
      website,
      whatsapp,
      phoneLink,
      email
    ].filter(Boolean).join("");

    // ==========================================
    // 12. LOGOTIPO Y FOTOGRAFÍA
    // ==========================================

    const logoUrl = clean(d.logo)
      ? safeUrl(d.logo)
      : "";

    const photoUrl = safeUrl(d.foto || "foto.svg") || "foto.svg";

    // ==========================================
    // 13. CONSTRUCCIÓN DE LA TARJETA
    // ==========================================

    root.innerHTML = `

      <main class="card-shell">

        ${logoUrl
  ? `
      <div class="brand-logo-container">
        <div class="brand-logo-line"></div>
        <img class="brand-logo"
             src="${esc(logoUrl)}"
             alt="Logotipo">
      </div>
    `
  : ""}

        <img class="profile-photo"
             src="${esc(photoUrl)}"
             alt="${esc(d.nombre || "Fotografía")}">

        <h1 class="profile-name">
          ${esc(d.nombre)}
        </h1>

        ${clean(d.cargo)
          ? `
            <p class="profile-role">
              ${esc(d.cargo)}
            </p>
          `
          : ""}

        ${descriptionBox}

        ${clean(d.ubicacion)
          ? `
            <p class="profile-location">
              ${esc(d.ubicacion)}
            </p>
          `
          : ""}

        <div class="accent-line"></div>

        ${channels
          ? `
            <section class="channels-section">

              <h2 class="section-title">
                Conecta conmigo
              </h2>

              <nav class="channels-grid">
                ${channels}
              </nav>

            </section>
          `
          : ""}

        ${saveContact}

        <footer class="card-footer">

          ${clean(d.nombre)
            ? `<strong>${esc(d.nombre)}</strong>`
            : ""}

          ${clean(d.lema)
            ? `<p>${esc(d.lema)}</p>`
            : ""}

          © ${new Date().getFullYear()}
          · ${esc(d.marca || "Identidad Digital")}

        </footer>

      </main>

    `;

    // ==========================================
    // 14. GENERAR CONTACTO PERSONALIZADO
    // ==========================================

    const saveContactButton = root.querySelector(
      "[data-save-contact]"
    );

    if (saveContactButton) {
      saveContactButton.addEventListener("click", event => {
        event.preventDefault();

        const vcardEscape = value =>
          clean(value)
            .replace(/\\/g, "\\\\")
            .replace(/\r?\n/g, "\\n")
            .replace(/,/g, "\\,")
            .replace(/;/g, "\\;");

        const fullName = clean(d.nombre);
        const nameParts = fullName.split(/\s+/).filter(Boolean);

        const givenName = nameParts.length > 2
          ? nameParts.slice(0, -2).join(" ")
          : (nameParts[0] || "");

        const familyName = nameParts.length > 2
          ? nameParts.slice(-2).join(" ")
          : nameParts.slice(1).join(" ");

        const contactPhone = phoneDigits(
          d.contacto?.telefono || d.contacto?.whatsapp
        );

        const contactEmail = clean(d.contacto?.correo);
        const contactTitle = clean(d.cargo);
        const contactWebsite = clean(d.sitio_web);
        const organization = clean(d.marca);

        const vcardLines = [
          "BEGIN:VCARD",
          "VERSION:3.0",
          `N:${vcardEscape(familyName)};${vcardEscape(givenName)};;;`,
          `FN:${vcardEscape(fullName)}`
        ];

        if (contactTitle) {
          vcardLines.push(`TITLE:${vcardEscape(contactTitle)}`);
        }

        if (organization) {
          vcardLines.push(`ORG:${vcardEscape(organization)}`);
        }

        if (contactPhone) {
          const internationalContactPhone =
            contactPhone.startsWith("51")
              ? contactPhone
              : "51" + contactPhone;

          vcardLines.push(
            `TEL;TYPE=CELL:+${internationalContactPhone}`
          );
        }

        if (contactEmail) {
          vcardLines.push(
            `EMAIL;TYPE=INTERNET:${vcardEscape(contactEmail)}`
          );
        }

        if (/^https?:\/\//i.test(contactWebsite)) {
          vcardLines.push(
            `URL:${vcardEscape(contactWebsite)}`
          );
        }

        vcardLines.push("END:VCARD");

        const vcardContent =
          vcardLines.join("\r\n") + "\r\n";

        const blob = new Blob(
          [vcardContent],
          { type: "text/vcard;charset=utf-8" }
        );

        const fileUrl = URL.createObjectURL(blob);

        // Abrir la ficha VCF para facilitar su importación
        // a Contactos en dispositivos móviles.
        const openLink = document.createElement("a");

        openLink.href = fileUrl;
        openLink.target = "_blank";
        openLink.rel = "noopener";
        openLink.style.display = "none";

        document.body.appendChild(openLink);
        openLink.click();
        openLink.remove();

        // Liberar el recurso temporal después de abrirlo.
        setTimeout(() => {
          URL.revokeObjectURL(fileUrl);
        }, 60000);
      });
    }

  } catch (error) {

    console.error("Error al generar la tarjeta:", error);

    root.innerHTML = `
      <main class="card-shell">
        <p>
          No se pudo cargar la información de la tarjeta.
          Verifica el archivo datos.json.
        </p>
      </main>
    `;

  }

})();
