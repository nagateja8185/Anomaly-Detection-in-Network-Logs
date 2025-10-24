import http.server
import socketserver
import os
import pandas as pd
import matplotlib.pyplot as plt
import webbrowser

# --- CONFIG ---
UPLOAD_DIR = 'data'
RESULT_DIR = 'results'
DASHBOARD_FILE = 'dashboard.html'
PORT = 8000

os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(RESULT_DIR, exist_ok=True)

# ===========================
# Anomaly Detection Function
# ===========================
def process_csv(csv_path):
    df = pd.read_csv(csv_path)

    # Detect anomalies
    bytes_sent_threshold = df['bytes_sent'].quantile(0.95)
    bytes_received_threshold = df['bytes_received'].quantile(0.95)

    anomalies = df[
        (df['status'] == 'FAILED') |
        (df['bytes_sent'] > bytes_sent_threshold) |
        (df['bytes_received'] > bytes_received_threshold)
    ]

    anomalies_path = os.path.join(RESULT_DIR, 'anomalies.csv')
    anomalies.to_csv(anomalies_path, index=False)

    # Generate charts as images
    status_counts = df['status'].value_counts()
    plt.figure(figsize=(10,8))
    status_counts.plot(kind='bar', color=['#0288D1','red'])
    plt.title('Connection Status')
    plt.ylabel('Count')
    plt.savefig(os.path.join(RESULT_DIR, 'failed_vs_success.png'))
    plt.close()

    plt.figure(figsize=(10,8))
    plt.hist(df['bytes_sent'], bins=20, alpha=0.5, label='Bytes Sent')
    plt.hist(df['bytes_received'], bins=20, alpha=0.5, label='Bytes Received')
    plt.legend()
    plt.title('Bytes Sent/Received Distribution')
    plt.xlabel('Bytes')
    plt.ylabel('Frequency')
    plt.savefig(os.path.join(RESULT_DIR, 'bytes_distribution.png'))
    plt.close()

    # Generate HTML dashboard
    html_content = f"""
    <html>
    <head>
    <title>Network Log Anomaly Detection Dashboard</title>
    <style>
    :root {{
        --bg-color: #E0F7FA;
        --text-color: #01579B;
        --card-bg: rgba(255,255,255,0.95);
        --btn-bg: #0288D1;
        --btn-hover: #0277BD;
    }}
    [data-theme="dark"] {{
        --bg-color: #1e1e2f;
        --text-color: #f0f0f0;
        --card-bg: rgba(40,40,50,0.95);
        --btn-bg: #2196F3;
        --btn-hover: #1976D2;
    }}
    body {{
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        margin: 20px;
        background-color: var(--bg-color);
        color: var(--text-color);
        transition: all 0.3s;
    }}
    .header {{
        display: flex; justify-content: space-between; align-items: center;
    }}
    h1 {{ margin: 0 0 20px 0; }}
    .theme-toggle {{
        cursor: pointer;
        padding: 8px 14px;
        background-color: var(--btn-bg);
        color: white;
        border-radius: 6px;
        text-decoration: none;
        font-weight: bold;
        transition: 0.3s;
    }}
    .theme-toggle:hover {{ background-color: var(--btn-hover); }}
    .card {{
        background-color: var(--card-bg);
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        margin-bottom: 20px;
        transition: transform 0.3s, box-shadow 0.3s;
    }}
    .card:hover {{
        transform: translateY(-5px);
        box-shadow: 0 8px 25px rgba(0,0,0,0.15);
    }}
    table {{ border-collapse: collapse; width: 100%; border-radius: 8px; overflow: hidden; }}
    th, td {{ border: 1px solid #ddd; padding: 8px; }}
    th {{ background-color: var(--btn-bg); color: white; }}
    tr:nth-child(even) {{ background-color: rgba(0,0,0,0.05); }}
    tr:hover {{ background-color: rgba(0,0,0,0.1); }}
    .btn {{
        display: inline-block;
        padding: 10px 22px;
        background-color: var(--btn-bg);
        color: white;
        text-decoration: none;
        border-radius: 6px;
        margin-top: 12px;
        transition: background-color 0.3s, transform 0.2s;
    }}
    .btn:hover {{ background-color: var(--btn-hover); transform: translateY(-2px); }}
    .charts {{ display: flex; gap: 20px; flex-wrap: wrap; }}
    .charts img {{ max-width: 100%; border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.1); transition: transform 0.3s; }}
    .charts img:hover {{ transform: scale(1.02); }}
    #searchInput {{
        width: 100%;
        padding: 8px 12px;
        margin-bottom: 12px;
        border-radius: 6px;
        border: 1px solid #ccc;
        font-size: 14px;
    }}
    </style>
    </head>
    <body>
    <div class="header">
        <h1>Network Log Anomaly Detection Dashboard</h1>
        <a class="theme-toggle" id="themeBtn" onclick="toggleTheme()">🌙 Dark</a>
    </div>

    <div class="card">
        <h2>Summary</h2>
        <ul>
            <li>Total Logs: {len(df)}</li>
            <li>Total Anomalies: {len(anomalies)}</li>
            <li>Failed Connections: {df['status'].value_counts().get('FAILED',0)}</li>
            <li>Top 5 Source IPs:</li>
            {''.join(f"<li>{ip}: {count}</li>" for ip, count in df['source_ip'].value_counts().head(5).items())}
        </ul>
    </div>

    <div class="card charts">
        <img src="{RESULT_DIR}/failed_vs_success.png" class="animated-chart" width="500">
        <img src="{RESULT_DIR}/bytes_distribution.png" class="animated-chart" width="500">
    </div>

    <div class="card">
        <h2>Anomalies Table</h2>
        <input type="text" id="searchInput" placeholder="🔍 Filter anomalies...">
        <table id="anomaliesTable">
            <tr>{''.join(f'<th>{col}</th>' for col in anomalies.columns)}</tr>
            {''.join('<tr>' + ''.join(f'<td>{row[col]}</td>' for col in anomalies.columns) + '</tr>' for idx, row in anomalies.iterrows())}
        </table>
    </div>

    <div>
        <a class="btn" href="{anomalies_path}" download>⬇ Download Anomalies CSV</a>
        <a class="btn" href="http://localhost:{PORT}">🔄 Re-upload Another File</a>
    </div>

    <script>
    // Theme toggle
    function toggleTheme(){{
        let current = document.documentElement.getAttribute("data-theme");
        if(current === "dark"){{
            document.documentElement.setAttribute("data-theme", "light");
            localStorage.setItem("theme", "light");
            document.getElementById('themeBtn').innerText = '🌙 Dark';
        }} else {{
            document.documentElement.setAttribute("data-theme", "dark");
            localStorage.setItem("theme", "dark");
            document.getElementById('themeBtn').innerText = '☀ Light';
        }}
    }}
    let savedTheme = localStorage.getItem("theme") || "light";
    document.documentElement.setAttribute("data-theme", savedTheme);
    document.getElementById('themeBtn').innerText = savedTheme==="dark" ? '☀ Light':'🌙 Dark';

    // Animate charts
    document.querySelectorAll('.animated-chart').forEach(img => {{
        img.style.transform = 'scaleY(0)';
        img.style.transition = 'transform 1s ease';
        setTimeout(() => {{
            img.style.transform = 'scaleY(1)';
        }}, 100);
        img.style.transformOrigin = 'bottom';
    }});

    // Table filter
    document.getElementById('searchInput').addEventListener('keyup', function() {{
        let filter = this.value.toLowerCase();
        let rows = document.querySelectorAll('#anomaliesTable tr:not(:first-child)');
        rows.forEach(row => {{
            let text = row.innerText.toLowerCase();
            row.style.display = text.includes(filter) ? '' : 'none';
        }});
    }});
    </script>
    </body>
    </html>
    """

    with open(DASHBOARD_FILE, 'w', encoding='utf-8') as f:
        f.write(html_content)

    webbrowser.open('file://' + os.path.realpath(DASHBOARD_FILE))
    print("✅ Dashboard generated and opened in browser!")


# ===========================
# Simple Upload Server
# ===========================
class UploadHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            html = f"""
            <html><body>
            <h2>Upload Network Log CSV</h2>
            <form enctype="multipart/form-data" method="post" action="/upload">
                <input type="file" name="file" accept=".csv" required>
                <input type="submit" value="Upload & Analyze">
            </form>
            </body></html>
            """
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(html.encode())

    def do_POST(self):
        if self.path == '/upload':
            content_length = int(self.headers['Content-Length'])
            body = self.rfile.read(content_length)
            boundary = self.headers['Content-Type'].split("boundary=")[1].encode()
            parts = body.split(b'--' + boundary)

            for part in parts:
                if b'filename=' in part:
                    file_content = part.split(b'\r\n\r\n', 1)[1].rsplit(b'\r\n',1)[0]
                    filepath = os.path.join(UPLOAD_DIR, 'network_log.csv')
                    with open(filepath, "wb") as f:
                        f.write(file_content)
                    self.send_response(200)
                    self.send_header("Content-type", "text/html")
                    self.end_headers()
                    self.wfile.write(b"<h3>File uploaded successfully!</h3><p>Processing...</p>")
                    process_csv(filepath)
                    return

# ===========================
# Run Server
# ===========================
with socketserver.TCPServer(("", PORT), UploadHandler) as httpd:
    print(f"🚀 Server running at http://localhost:{PORT}")
    print("Open the link in your browser to upload CSV file.")
    httpd.serve_forever()
