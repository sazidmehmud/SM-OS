// Update Clock
function updateClock() {
    const now = new Date();
    const hours = String(now.getHours()).padStart(2, '0');
    const minutes = String(now.getMinutes()).padStart(2, '0');
    document.getElementById('clock').textContent = `${hours}:${minutes}`;
}
setInterval(updateClock, 1000);
updateClock();

// Toggle App Drawer
function toggleDrawer() {
    const drawer = document.getElementById('app-drawer');
    drawer.classList.toggle('open');
}

// --- SM Store Logic ---

const storeApps = [
    { id: 'htop', name: 'htop', desc: 'Interactive process viewer', icon: '📊' },
    { id: 'neofetch', name: 'Neofetch', desc: 'System information tool', icon: '💻' },
    { id: 'firefox', name: 'Firefox', desc: 'Web Browser for X11', icon: '🌐' },
    { id: 'python', name: 'Python 3', desc: 'Programming Language', icon: '🐍' }
];

function openApp(appId) {
    if (appId === 'store-app') {
        renderStore();
    }
    const appWindow = document.getElementById(appId);
    if (appWindow) {
        appWindow.classList.add('active');
    }
}

function closeApp(appId) {
    const appWindow = document.getElementById(appId);
    if (appWindow) {
        appWindow.classList.remove('active');
    }
}

function renderStore() {
    const list = document.getElementById('store-list');
    list.innerHTML = ''; 

    storeApps.forEach(app => {
        const card = document.createElement('div');
        card.className = 'store-card';
        card.innerHTML = `
            <div class="icon">${app.icon}</div>
            <div class="info">
                <h3>${app.name}</h3>
                <p>${app.desc}</p>
            </div>
            <button class="install-btn" onclick="installApp('${app.id}', this)">Install</button>
        `;
        list.appendChild(card);
    });
}

async function installApp(appId, btn) {
    btn.innerText = "Installing...";
    btn.style.background = "#ff9800";

    try {
        const response = await fetch('/api/install', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ app_id: appId })
        });
        
        const result = await response.json();
        
        if (result.status === 'success') {
            btn.innerText = "Installed";
            btn.style.background = "#4CAF50";
            alert(`✅ ${appId} সফলভাবে ইনস্টল হয়েছে!`);
        } else {
            throw new Error(result.message);
        }
    } catch (error) {
        btn.innerText = "Failed";
        btn.style.background = "#f44336";
        alert(`❌ ইনস্টল ব্যর্থ হয়েছে: ${error.message}`);
    }
}
