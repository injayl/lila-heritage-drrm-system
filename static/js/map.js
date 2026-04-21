document.addEventListener("DOMContentLoaded", function () {

    // ── MAP INIT ──────────────────────────────────────────────────
    var map = L.map('map').setView([9.607, 124.108], 14);
  
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
      attribution: '© <a href="https://openstreetmap.org">OpenStreetMap</a>'
    }).addTo(map);
  
    // ── RISK ICON FACTORY ─────────────────────────────────────────
    function riskIcon(risk) {
      const colors = { High: '#e74c3c', Medium: '#e67e22', Low: '#27ae60' };
      const color  = colors[risk] || '#52b788';
      return L.divIcon({
        className: '',
        html: `<div style="
          background:${color};
          width:28px; height:28px;
          border-radius:50% 50% 50% 0;
          transform:rotate(-45deg);
          border:3px solid white;
          box-shadow:0 2px 6px rgba(0,0,0,.3);
        "></div>`,
        iconSize:   [28, 28],
        iconAnchor: [14, 28]
      });
    }
  
    // ── RENDER SITES ──────────────────────────────────────────────
    let markers = [];
  
    function renderSites() {
      markers.forEach(m => map.removeLayer(m));
      markers = [];
  
      const search = (document.getElementById("searchBox")?.value || "").toLowerCase();
      const filter = document.getElementById("riskFilter")?.value || "All";
  
      window.sitesData.forEach(site => {
        const { id, name, latitude: lat, longitude: lng, risk_level: risk } = site;
  
        if (!lat || !lng) return;
        if (filter !== "All" && risk !== filter) return;
        if (search && !name.toLowerCase().includes(search)) return;
  
        const riskClass = (risk || "").toLowerCase();
  
        const marker = L.marker([lat, lng], { icon: riskIcon(risk) }).addTo(map);
  
        marker.bindPopup(`
          <div class="popup-card">
            <div class="popup-title">${name}</div>
            <span class="popup-risk-badge ${riskClass}">${risk || 'Unknown'} Risk</span>
            <br>
            <a href="/site/${id}" class="popup-link">View Details →</a>
          </div>
        `, { maxWidth: 220 });
  
        markers.push(marker);
      });
    }
  
    // ── SEARCH & FILTER ───────────────────────────────────────────
    document.getElementById("searchBox")?.addEventListener("input",  renderSites);
    document.getElementById("riskFilter")?.addEventListener("change", renderSites);
  
    // ── ROUTE TOGGLE ──────────────────────────────────────────────
    let routeLayer   = null;
    let routeVisible = false;
  
    document.getElementById("toggleRoute")?.addEventListener("click", async function () {
      if (!routeVisible) {
        const coords = window.sitesData
          .filter(s => s.latitude && s.longitude)
          .map(s => `${s.longitude},${s.latitude}`)
          .join(";");
  
        if (!coords) return;
  
        this.textContent = "Loading…";
        this.disabled = true;
  
        try {
          const res  = await fetch(`https://router.project-osrm.org/route/v1/driving/${coords}?overview=full&geometries=geojson`);
          const data = await res.json();
          const latlngs = data.routes[0].geometry.coordinates.map(c => [c[1], c[0]]);
  
          routeLayer = L.polyline(latlngs, {
            color: '#2d6a4f',
            weight: 4,
            opacity: .75,
            dashArray: '8, 6'
          }).addTo(map);
  
          routeVisible    = true;
          this.textContent = "Hide Route";
          this.classList.add("active");
        } catch (e) {
          alert("Could not load route. Please try again.");
        } finally {
          this.disabled = false;
        }
  
      } else {
        map.removeLayer(routeLayer);
        routeVisible    = false;
        this.textContent = "Show Route";
        this.classList.remove("active");
      }
    });
  
    // ── NAVIGATION (used from site.html) ─────────────────────────
    window.navigateTo = function (lat, lng) {
      if (!navigator.geolocation) {
        window.open(`https://www.google.com/maps/search/${lat},${lng}`, "_blank");
        return;
      }
      navigator.geolocation.getCurrentPosition(
        pos => {
          const url = `https://www.google.com/maps/dir/${pos.coords.latitude},${pos.coords.longitude}/${lat},${lng}`;
          window.open(url, "_blank");
        },
        () => window.open(`https://www.google.com/maps/search/${lat},${lng}`, "_blank")
      );
    };
  
    // ── ADMIN: SHOW REPORT PINS ───────────────────────────────────
    if (window.userRole === "admin") {
      (window.reportsData || []).forEach(r => {
        if (r.latitude && r.longitude) {
          L.circleMarker([r.latitude, r.longitude], {
            radius: 7,
            color: '#e74c3c',
            fillColor: '#e74c3c',
            fillOpacity: .6,
            weight: 2
          }).addTo(map).bindPopup(`<b>Report:</b> ${r.report_text || ''}`);
        }
      });
    }
  
    // ── BOUNDARY + INITIAL RENDER ────────────────────────────────
    fetch('/static/data/lila_boundary.geojson')
      .then(r => r.json())
      .then(data => {
        L.geoJSON(data, {
          style: {
            color: '#52b788',
            weight: 2.5,
            dashArray: '6 5',
            fillOpacity: .04
          }
        }).addTo(map);
  
        renderSites();
      })
      .catch(() => renderSites()); // render even if boundary fails
  
  });