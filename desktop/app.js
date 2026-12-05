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

// Dummy App Data
const storeApps = [
    { id: 'htop', name: 'htop', desc: 'Interactive process viewer', icon: '📊', cmd: 'pkg install htop -y' },
    { id: 'neofetch', name: 'Neofetch', desc: 'System information tool', icon: '💻', cmd: 'pkg install neofetch -y' },
    { id: 'firefox', name: 'Firefox', desc: 'Web Browser for X11', icon: '🌐', cmd: 'pkg install firefox -y' },
    { id: 'python', name: 'Python 3', desc: 'Programming Language', icon: '🐍', cmd: 'pkg install python -y' }
];

// Open App Window
function openApp(appId) {
    if (appId === 'store-app') {
        renderStore();
    }
    const appWindow = document.getElementById(appId);
    if (appWindow) {
        appWindow.classList.add('active');
    }
}

// Close App Window
function closeApp(appId) {
    const appWindow = document.getElementById(appId);
    if (appWindow) {
        appWindow.classList.remove('active');
    }
}

// Render Store Apps
function renderStore() {
    const list = document.getElementById('store-list');
    list.innerHTML = ''; // Clear previous

    storeApps.forEach(app => {
        const card = document.createElement('div');
        card.className = 'store-card';
        card.innerHTML = `
            <div class="icon">${app.icon}</div>
            <div class="info">
                <h3>${app.name}</h3>
                <p>${app.desc}</p>
            </div>
            <button class="install-btn" onclick="installApp('${app.id}')">Install</button>
        `;
        list.appendChild(card);
    });
}

// Install App (Alert for now)
function installApp(appId) {
    alert(`Installing ${appId}...\n(Backend script connection will be added soon!)`);
}
