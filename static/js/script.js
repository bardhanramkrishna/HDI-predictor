function showTab(tab) {
  document.getElementById("panelSingle").style.display = tab === "single" ? "block" : "none";
  document.getElementById("panelCompare").style.display = tab === "compare" ? "block" : "none";
  document.getElementById("tabSingle").classList.toggle("active", tab === "single");
  document.getElementById("tabCompare").classList.toggle("active", tab === "compare");
}

function badgeClass(label) {
  return "category-badge badge-" + label.replace(/\s+/g, "-");
}

function renderImportanceBars(importances) {
  if (!importances) return "";
  const labels = {
    life_expectancy: "Life Expectancy",
    mean_schooling: "Mean Schooling",
    expected_schooling: "Expected Schooling",
    gni_per_capita: "GNI per Capita"
  };
  let html = '<div class="importance-bars">';
  for (const key in importances) {
    const pct = Math.round(importances[key] * 100);
    html += `
      <div class="importance-row">
        <div class="importance-label"><span>${labels[key] || key}</span><span>${pct}%</span></div>
        <div class="importance-track"><div class="importance-fill" style="width:${pct}%"></div></div>
      </div>`;
  }
  html += "</div>";
  return html;
}

document.addEventListener("DOMContentLoaded", function () {
  const sampleSelect = document.getElementById("sampleCountry");
  if (sampleSelect) {
    sampleSelect.addEventListener("change", async function () {
      if (!this.value) return;
      const res = await fetch(`/api/sample/${encodeURIComponent(this.value)}`);
      const json = await res.json();
      if (json.success) {
        document.getElementById("life_expectancy").value = json.data.life_expectancy;
        document.getElementById("mean_schooling").value = json.data.mean_schooling;
        document.getElementById("expected_schooling").value = json.data.expected_schooling;
        document.getElementById("gni_per_capita").value = json.data.gni_per_capita;
      }
    });
  }

  const predictForm = document.getElementById("predictForm");
  if (predictForm) {
    predictForm.addEventListener("submit", async function (e) {
      e.preventDefault();
      const payload = {
        life_expectancy: document.getElementById("life_expectancy").value,
        mean_schooling: document.getElementById("mean_schooling").value,
        expected_schooling: document.getElementById("expected_schooling").value,
        gni_per_capita: document.getElementById("gni_per_capita").value,
      };
      const res = await fetch("/api/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
      });
      const json = await res.json();
      const box = document.getElementById("resultBox");

      if (!json.success) {
        box.innerHTML = `<div class="result-box"><p class="error-text">${json.error}</p></div>`;
        return;
      }

      box.innerHTML = `
        <div class="result-box">
          <div class="${badgeClass(json.prediction)}">${json.prediction} HDI</div>
          <p>${json.explanation}</p>
          ${renderImportanceBars(featureImportances)}
        </div>`;
    });
  }

  const compareForm = document.getElementById("compareForm");
  if (compareForm) {
    compareForm.addEventListener("submit", async function (e) {
      e.preventDefault();
      const payload = {
        country_a: document.getElementById("countryA").value,
        country_b: document.getElementById("countryB").value,
      };
      const res = await fetch("/api/compare", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
      });
      const json = await res.json();
      const box = document.getElementById("compareResult");

      if (!json.success) {
        box.innerHTML = `<p class="error-text">${json.error}</p>`;
        return;
      }

      function card(c) {
        return `
          <div class="compare-card">
            <h3>${c.name}</h3>
            <div class="${badgeClass(c.prediction)}">${c.prediction} HDI</div>
            <div class="stat-line"><span>Life Expectancy</span><span>${c.life_expectancy}</span></div>
            <div class="stat-line"><span>Mean Schooling</span><span>${c.mean_schooling}</span></div>
            <div class="stat-line"><span>Expected Schooling</span><span>${c.expected_schooling}</span></div>
            <div class="stat-line"><span>GNI per Capita</span><span>$${c.gni_per_capita}</span></div>
          </div>`;
      }

      box.innerHTML = `<div class="compare-grid">${card(json.country_a)}${card(json.country_b)}</div>`;
    });
  }
});