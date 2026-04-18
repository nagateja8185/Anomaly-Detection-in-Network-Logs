// Dashboard JavaScript - Charts and Interactivity
let charts = {};

// Chart color configurations
const chartColors = {
    light: {
        text: '#1e293b',
        grid: '#e2e8f0',
        background: 'rgba(59, 130, 246, 0.1)'
    },
    dark: {
        text: '#f1f5f9',
        grid: '#334155',
        background: 'rgba(59, 130, 246, 0.2)'
    }
};

// Initialize when DOM is ready
document.addEventListener('DOMContentLoaded', function() {
    initializeCharts();
    initializeTableFeatures();
    loadSavedTheme();
});

// Theme Toggle
function toggleTheme() {
    const current = document.body.getAttribute('data-theme');
    const newTheme = current === 'dark' ? 'light' : 'dark';
    document.body.setAttribute('data-theme', newTheme);
    localStorage.setItem('theme', newTheme);
    updateThemeButton(newTheme);
    updateChartsTheme(newTheme);
}

function updateThemeButton(theme) {
    const icon = document.getElementById('themeIcon');
    const text = document.getElementById('themeText');
    if (icon && text) {
        if (theme === 'dark') {
            icon.textContent = '☀️';
            text.textContent = 'Light Mode';
        } else {
            icon.textContent = '🌙';
            text.textContent = 'Dark Mode';
        }
    }
}

function loadSavedTheme() {
    const savedTheme = localStorage.getItem('theme') || 'light';
    document.body.setAttribute('data-theme', savedTheme);
    updateThemeButton(savedTheme);
}

// Initialize all charts
function initializeCharts() {
    // Status Chart
    const statusCtx = document.getElementById('statusChart');
    if (statusCtx) {
        const savedTheme = localStorage.getItem('theme') || 'light';
        charts.status = new Chart(statusCtx.getContext('2d'), {
            type: 'doughnut',
            data: window.statusData || {
                labels: ['OK', 'FAILED'],
                datasets: [{
                    data: [0, 0],
                    backgroundColor: ['#10b981', '#ef4444'],
                    borderWidth: 0
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom',
                        labels: { color: chartColors[savedTheme].text }
                    }
                }
            }
        });
    }
    
    // Protocol Chart
    const protocolCtx = document.getElementById('protocolChart');
    if (protocolCtx) {
        const savedTheme = localStorage.getItem('theme') || 'light';
        charts.protocol = new Chart(protocolCtx.getContext('2d'), {
            type: 'pie',
            data: window.protocolData || {
                labels: ['Unknown'],
                datasets: [{
                    data: [1],
                    backgroundColor: ['#3b82f6', '#8b5cf6', '#f59e0b', '#10b981'],
                    borderWidth: 0
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom',
                        labels: { color: chartColors[savedTheme].text }
                    }
                }
            }
        });
    }
    
    // Bytes Chart
    const bytesCtx = document.getElementById('bytesChart');
    if (bytesCtx) {
        const savedTheme = localStorage.getItem('theme') || 'light';
        charts.bytes = new Chart(bytesCtx.getContext('2d'), {
            type: 'bar',
            data: window.bytesData || {
                labels: ['Average', 'Maximum'],
                datasets: [{
                    label: 'Bytes Sent',
                    data: [0, 0],
                    backgroundColor: 'rgba(59, 130, 246, 0.8)',
                    borderColor: '#3b82f6',
                    borderWidth: 2
                }, {
                    label: 'Bytes Received',
                    data: [0, 0],
                    backgroundColor: 'rgba(139, 92, 246, 0.8)',
                    borderColor: '#8b5cf6',
                    borderWidth: 2
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        labels: { color: chartColors[savedTheme].text }
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        ticks: { color: chartColors[savedTheme].text },
                        grid: { color: chartColors[savedTheme].grid }
                    },
                    x: {
                        ticks: { color: chartColors[savedTheme].text },
                        grid: { color: chartColors[savedTheme].grid }
                    }
                }
            }
        });
    }
    
    // Hourly Chart
    const hourlyCtx = document.getElementById('hourlyChart');
    if (hourlyCtx) {
        const savedTheme = localStorage.getItem('theme') || 'light';
        charts.hourly = new Chart(hourlyCtx.getContext('2d'), {
            type: 'line',
            data: window.hourlyData || {
                labels: Array.from({length: 24}, (_, i) => i),
                datasets: [{
                    label: 'Traffic Volume',
                    data: Array(24).fill(0),
                    borderColor: '#667eea',
                    backgroundColor: 'rgba(102, 126, 234, 0.1)',
                    borderWidth: 3,
                    fill: true,
                    tension: 0.4
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        labels: { color: chartColors[savedTheme].text }
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        ticks: { color: chartColors[savedTheme].text },
                        grid: { color: chartColors[savedTheme].grid }
                    },
                    x: {
                        ticks: { color: chartColors[savedTheme].text },
                        grid: { color: chartColors[savedTheme].grid }
                    }
                }
            }
        });
    }
    
    // Top Sources Chart
    const sourcesCtx = document.getElementById('topSourcesChart');
    if (sourcesCtx) {
        const savedTheme = localStorage.getItem('theme') || 'light';
        charts.sources = new Chart(sourcesCtx.getContext('2d'), {
            type: 'bar',
            data: window.sourcesData || {
                labels: [],
                datasets: [{
                    label: 'Connection Count',
                    data: [],
                    backgroundColor: 'rgba(102, 126, 234, 0.8)',
                    borderColor: '#667eea',
                    borderWidth: 2
                }]
            },
            options: {
                indexAxis: 'y',
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        labels: { color: chartColors[savedTheme].text }
                    }
                },
                scales: {
                    x: {
                        beginAtZero: true,
                        ticks: { color: chartColors[savedTheme].text },
                        grid: { color: chartColors[savedTheme].grid }
                    },
                    y: {
                        ticks: { color: chartColors[savedTheme].text },
                        grid: { color: chartColors[savedTheme].grid }
                    }
                }
            }
        });
    }
}

function updateChartsTheme(theme) {
    const colors = chartColors[theme];
    Object.values(charts).forEach(chart => {
        if (chart.options.plugins.legend) {
            chart.options.plugins.legend.labels.color = colors.text;
        }
        if (chart.options.scales.x) {
            chart.options.scales.x.ticks.color = colors.text;
            chart.options.scales.x.grid.color = colors.grid;
        }
        if (chart.options.scales.y) {
            chart.options.scales.y.ticks.color = colors.text;
            chart.options.scales.y.grid.color = colors.grid;
        }
        chart.update();
    });
}

// Table Features
function initializeTableFeatures() {
    initializeSearch();
    initializePagination();
}

// Table Search
function initializeSearch() {
    const searchInput = document.getElementById('searchInput');
    if (searchInput) {
        searchInput.addEventListener('keyup', function() {
            const filter = this.value.toLowerCase();
            const rows = document.querySelectorAll('#anomaliesTable tbody tr');
            rows.forEach(row => {
                const text = row.textContent.toLowerCase();
                row.style.display = text.includes(filter) ? '' : 'none';
            });
        });
    }
}

// Table Sorting
let sortDirection = {};

function sortTable(columnIndex) {
    const table = document.getElementById('anomaliesTable');
    if (!table) return;
    
    const tbody = table.querySelector('tbody');
    const rows = Array.from(tbody.querySelectorAll('tr'));
    
    sortDirection[columnIndex] = !sortDirection[columnIndex];
    const direction = sortDirection[columnIndex] ? 1 : -1;
    
    rows.sort((a, b) => {
        const aText = a.cells[columnIndex].textContent.trim();
        const bText = b.cells[columnIndex].textContent.trim();
        
        const aNum = parseFloat(aText.replace(/,/g, ''));
        const bNum = parseFloat(bText.replace(/,/g, ''));
        
        if (!isNaN(aNum) && !isNaN(bNum)) {
            return (aNum - bNum) * direction;
        }
        
        return aText.localeCompare(bText) * direction;
    });
    
    rows.forEach(row => tbody.appendChild(row));
}

// Pagination
let currentPage = 1;
const rowsPerPage = 20;

function initializePagination() {
    updatePagination();
}

function updatePagination() {
    const tbody = document.querySelector('#anomaliesTable tbody');
    if (!tbody) return;
    
    const rows = Array.from(tbody.querySelectorAll('tr'));
    const totalPages = Math.ceil(rows.length / rowsPerPage);
    
    rows.forEach((row, index) => {
        row.style.display = (index >= (currentPage - 1) * rowsPerPage && 
                           index < currentPage * rowsPerPage) ? '' : 'none';
    });
    
    const pageInfo = document.getElementById('pageInfo');
    const prevBtn = document.getElementById('prevBtn');
    const nextBtn = document.getElementById('nextBtn');
    
    if (pageInfo) {
        pageInfo.textContent = `Page ${currentPage} of ${totalPages}`;
    }
    if (prevBtn) {
        prevBtn.disabled = currentPage === 1;
    }
    if (nextBtn) {
        nextBtn.disabled = currentPage === totalPages;
    }
}

function changePage(direction) {
    currentPage += direction;
    updatePagination();
}
