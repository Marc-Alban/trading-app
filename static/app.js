const REFRESH_MS = 30000;

const els = {
    banner: document.getElementById('status-banner'),
    balance: document.getElementById('balance'),
    orders: document.getElementById('orders'),
    history: document.getElementById('history'),
    error: document.getElementById('error'),
};

function showError(message) {
    els.error.textContent = message;
    els.error.hidden = false;
}

function clearError() {
    els.error.hidden = true;
    els.error.textContent = '';
}

function setPanel(el, text) {
    el.textContent = text;
}

async function fetchJson(url) {
    const response = await fetch(url);
    if (!response.ok) {
        throw new Error(`${url} a répondu ${response.status}`);
    }
    return response.json();
}

async function loadStatus() {
    try {
        const status = await fetchJson('/api/status');
        const isDemo = status.mode === 'demo';
        els.banner.classList.toggle('demo', isDemo);
        els.banner.classList.toggle('live', !isDemo);
        if (isDemo) {
            els.banner.textContent = 'Mode démo — ordres simulés, aucun ordre réel n\'est passé.';
        } else {
            els.banner.textContent = 'Mode live — les ordres passés sont réels. Vérifiez votre configuration.';
        }
        if (!status.order_endpoint_enabled) {
            showError('Le placement d\'ordres est désactivé : API_TOKEN n\'est pas configuré côté serveur.');
        } else {
            clearError();
        }
    } catch (err) {
        els.banner.hidden = true;
        showError(`État indisponible : ${err.message}`);
    }
}

async function fetchData() {
    const panels = [
        ['/api/balance', els.balance],
        ['/api/orders', els.orders],
        ['/api/history', els.history],
    ];
    const results = await Promise.allSettled(panels.map(([url]) => fetchJson(url)));
    let failures = 0;

    results.forEach((result, i) => {
        const [, el] = panels[i];
        if (result.status === 'fulfilled') {
            setPanel(el, JSON.stringify(result.value, null, 2));
        } else {
            failures += 1;
            setPanel(el, 'Indisponible');
        }
    });

    if (failures > 0) {
        showError(`${failures} requête(s) API en échec. Vérifiez que le serveur est démarré.`);
    } else {
        clearError();
    }
}

async function refresh() {
    await Promise.allSettled([loadStatus(), fetchData()]);
}

refresh();
setInterval(refresh, REFRESH_MS);
