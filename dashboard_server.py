import http.server
import socketserver
import os
import pandas as pd
import webbrowser
import json
import numpy as np

# --- CONFIG ---
UPLOAD_DIR = 'data'
RESULT_DIR = 'results'
DASHBOARD_FILE = 'dashboard.html'
PORT = 8000

os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(RESULT_DIR, exist_ok=True)

# ===========================
# Custom JSON Encoder for Numpy Types
# ===========================
class NumpyEncoder(json.JSONEncoder):
    """Custom JSON encoder that handles numpy data types"""
    def default(self, obj):
        if isinstance(obj, np.integer):
            return int(obj)
        elif isinstance(obj, np.floating):
            return float(obj)
        elif isinstance(obj, np.ndarray):
            return obj.tolist()
        elif isinstance(obj, pd.Timestamp):
            return obj.isoformat()
        return super().default(obj)

# ===========================
# Template Helper Functions
# ===========================
def read_template(template_name):
    """Read HTML template from templates folder"""
    template_path = os.path.join('templates', template_name)
    try:
        with open(template_path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return None

def serve_static_file(file_path):
    """Serve static files (CSS, JS)"""
    try:
        with open(file_path, 'rb') as f:
            content = f.read()
        return content, 200
    except FileNotFoundError:
        return b'File not found', 404

# ===========================
# Intelligent Column Detection
# ===========================
def detect_columns(df):
    """
    Intelligently detect and map columns from any network log CSV format.
    Returns a standardized column mapping dictionary.
    """
    columns = [col.lower().strip() for col in df.columns]
    original_columns = df.columns.tolist()
    
    mapping = {
        'timestamp': None,
        'source_ip': None,
        'destination_ip': None,
        'protocol': None,
        'bytes_sent': None,
        'bytes_received': None,
        'status': None,
        'duration': None,
        'service': None,
        'flag': None,
        'attack_type': None
    }
    
    # Timestamp detection
    timestamp_keywords = ['timestamp', 'time', 'date', 'datetime', 'start_time', 'starttime']
    for keyword in timestamp_keywords:
        for i, col in enumerate(columns):
            if keyword in col:
                mapping['timestamp'] = original_columns[i]
                break
        if mapping['timestamp']:
            break
    
    # Source IP detection
    source_ip_keywords = ['src_ip', 'source_ip', 'srcip', 'sourceip', 'src_addr', 'source_address', 
                          'src', 'source', 'client_ip', 'clientip']
    for keyword in source_ip_keywords:
        for i, col in enumerate(columns):
            # Exact match or contains keyword with word boundaries
            if keyword == col or (keyword in col and 'byte' not in col and 'count' not in col):
                mapping['source_ip'] = original_columns[i]
                break
        if mapping['source_ip']:
            break
    
    # Destination IP detection
    dest_ip_keywords = ['dst_ip', 'dest_ip', 'destination_ip', 'dstip', 'destip', 'dst_addr', 
                        'destination_address', 'dst', 'dest', 'destination', 'server_ip', 'serverip']
    for keyword in dest_ip_keywords:
        for i, col in enumerate(columns):
            # Exact match or contains keyword with word boundaries
            if keyword == col or (keyword in col and 'byte' not in col and 'count' not in col and 'host' not in col):
                mapping['destination_ip'] = original_columns[i]
                break
        if mapping['destination_ip']:
            break
    
    # Protocol detection
    protocol_keywords = ['protocol', 'proto', 'protocoltype', 'transport']
    for keyword in protocol_keywords:
        for i, col in enumerate(columns):
            if keyword in col:
                mapping['protocol'] = original_columns[i]
                break
        if mapping['protocol']:
            break
    
    # Bytes sent detection
    bytes_sent_keywords = ['bytes_sent', 'bytessent', 'src_bytes', 'srcbytes', 'sent_bytes', 
                           'sentbytes', 'out_bytes', 'outbytes', 'tx_bytes', 'txbytes']
    for keyword in bytes_sent_keywords:
        for i, col in enumerate(columns):
            if keyword == col or keyword.replace('_', '') in col.replace('_', ''):
                mapping['bytes_sent'] = original_columns[i]
                break
        if mapping['bytes_sent']:
            break
    
    # Bytes received detection
    bytes_recv_keywords = ['bytes_received', 'bytesreceived', 'dst_bytes', 'dstbytes', 'recv_bytes',
                           'recvbytes', 'received_bytes', 'in_bytes', 'inbytes', 'rx_bytes', 'rxbytes']
    for keyword in bytes_recv_keywords:
        for i, col in enumerate(columns):
            if keyword == col or keyword.replace('_', '') in col.replace('_', ''):
                mapping['bytes_received'] = original_columns[i]
                break
        if mapping['bytes_received']:
            break
    
    # Status detection
    status_keywords = ['status', 'state', 'connection_status', 'conn_status', 'result', 'outcome']
    for keyword in status_keywords:
        for i, col in enumerate(columns):
            if keyword in col:
                mapping['status'] = original_columns[i]
                break
        if mapping['status']:
            break
    
    # Duration detection (optional)
    duration_keywords = ['duration', 'dur', 'length', 'session_duration']
    for keyword in duration_keywords:
        for i, col in enumerate(columns):
            if keyword in col:
                mapping['duration'] = original_columns[i]
                break
        if mapping['duration']:
            break
    
    # Service detection (optional)
    service_keywords = ['service', 'svc', 'port_service']
    for keyword in service_keywords:
        for i, col in enumerate(columns):
            if keyword in col:
                mapping['service'] = original_columns[i]
                break
        if mapping['service']:
            break
    
    # Flag detection (optional)
    flag_keywords = ['flag', 'tcp_flag', 'flags']
    for keyword in flag_keywords:
        for i, col in enumerate(columns):
            if keyword in col:
                mapping['flag'] = original_columns[i]
                break
        if mapping['flag']:
            break
    
    # Attack type detection (optional)
    attack_keywords = ['attack', 'attack_type', 'label', 'class', 'classification', 'threat', 'intrusion']
    for keyword in attack_keywords:
        for i, col in enumerate(columns):
            if keyword in col:
                mapping['attack_type'] = original_columns[i]
                break
        if mapping['attack_type']:
            break
    
    return mapping


def standardize_dataframe(df, column_mapping):
    """
    Create a standardized dataframe with consistent column names.
    """
    df_standard = df.copy()
    
    # Rename columns based on mapping
    rename_dict = {}
    for standard_name, original_name in column_mapping.items():
        if original_name and original_name in df.columns:
            rename_dict[original_name] = standard_name
    
    df_standard = df_standard.rename(columns=rename_dict)
    
    # Convert numeric columns
    numeric_cols = ['bytes_sent', 'bytes_received', 'duration']
    for col in numeric_cols:
        if col in df_standard.columns:
            df_standard[col] = pd.to_numeric(df_standard[col], errors='coerce')
    
    # Standardize status values
    if 'status' in df_standard.columns:
        # Convert various status formats to standard OK/FAILED
        status_col = df_standard['status'].astype(str).str.upper().str.strip()
        
        failed_patterns = ['FAIL', 'ERROR', 'DENIED', 'REJECT', 'BLOCK', 'DROP', 
                          'REFUSED', 'TIMEOUT', 'CLOSED', 'RESET', 'RST', 'S0', 'SF']
        
        def normalize_status(status):
            if any(pattern in status for pattern in failed_patterns):
                return 'FAILED'
            elif status in ['OK', 'SUCCESS', 'ALLOW', 'ACCEPT', 'PASS', 'ESTABLISHED', 'SF']:
                return 'OK'
            else:
                return 'OK'  # Default to OK if unclear
        
        df_standard['status'] = status_col.apply(normalize_status)
    
    # Handle missing timestamp - create one if not present
    if 'timestamp' not in df_standard.columns:
        df_standard['timestamp'] = pd.date_range(start='2025-01-01', periods=len(df_standard), freq='s')
    
    # If no status column but attack_type exists, use it to derive status
    if 'status' not in df_standard.columns and 'attack_type' in df_standard.columns:
        # NSL-KDD style: 'normal' = OK, anything else = FAILED
        df_standard['status'] = df_standard['attack_type'].apply(
            lambda x: 'OK' if str(x).lower().strip() == 'normal' else 'FAILED'
        )
        print(f"ℹ️  Derived status from attack_type column")
    
    # Fill NaN values
    if 'bytes_sent' in df_standard.columns:
        df_standard['bytes_sent'] = df_standard['bytes_sent'].fillna(0)
    if 'bytes_received' in df_standard.columns:
        df_standard['bytes_received'] = df_standard['bytes_received'].fillna(0)
    if 'protocol' in df_standard.columns:
        df_standard['protocol'] = df_standard['protocol'].fillna('UNKNOWN')
    if 'source_ip' in df_standard.columns:
        df_standard['source_ip'] = df_standard['source_ip'].fillna('Unknown')
    if 'destination_ip' in df_standard.columns:
        df_standard['destination_ip'] = df_standard['destination_ip'].fillna('Unknown')
    
    return df_standard


# ===========================
# Anomaly Detection Function
# ===========================
def process_csv(csv_path):
    try:
        # Read CSV file
        df = pd.read_csv(csv_path)
        
        if df.empty:
            raise ValueError("The uploaded CSV file is empty.")
        
        print(f"📊 Loaded {len(df)} rows with columns: {list(df.columns)}")
        
        # Detect columns intelligently
        column_mapping = detect_columns(df)
        print(f"🔍 Detected column mapping: {column_mapping}")
        
        # Check if we have minimum required columns
        required_fields = []
        if column_mapping['bytes_sent']:
            required_fields.append('bytes_sent')
        if column_mapping['bytes_received']:
            required_fields.append('bytes_received')
        if column_mapping['status']:
            required_fields.append('status')
        
        if not required_fields:
            raise ValueError("Could not detect any standard network log columns (bytes_sent, bytes_received, or status). "
                           "Please ensure your CSV contains network traffic data.")
        
        # Standardize the dataframe
        df = standardize_dataframe(df, column_mapping)
        print(f"✅ Data standardized successfully")
        
        # Detect anomalies based on available data
        anomaly_conditions = []
        
        # Check for failed connections if status column exists
        if 'status' in df.columns:
            failed_condition = (df['status'] == 'FAILED')
            anomaly_conditions.append(failed_condition)
            print(f"📌 Found {failed_condition.sum()} failed connections")
        
        # Check for high bytes sent if column exists
        if 'bytes_sent' in df.columns:
            bytes_sent_threshold = df['bytes_sent'].quantile(0.95)
            high_sent = (df['bytes_sent'] > bytes_sent_threshold)
            anomaly_conditions.append(high_sent)
            print(f"📌 Bytes sent threshold (95th percentile): {bytes_sent_threshold:.2f}")
        
        # Check for high bytes received if column exists
        if 'bytes_received' in df.columns:
            bytes_received_threshold = df['bytes_received'].quantile(0.95)
            high_received = (df['bytes_received'] > bytes_received_threshold)
            anomaly_conditions.append(high_received)
            print(f"📌 Bytes received threshold (95th percentile): {bytes_received_threshold:.2f}")
        
        # Combine all anomaly conditions
        if anomaly_conditions:
            anomalies = df[anomaly_conditions[0]]
            for condition in anomaly_conditions[1:]:
                anomalies = pd.concat([anomalies, df[condition]]).drop_duplicates()
        else:
            anomalies = df.head(0)  # Empty dataframe with same structure
        
        print(f"⚠️  Detected {len(anomalies)} anomalies out of {len(df)} total records")
        
        # Save anomalies
        anomalies_path = os.path.join(RESULT_DIR, 'anomalies.csv')
        anomalies.to_csv(anomalies_path, index=False)
        
        # Prepare data for charts
        status_counts = df['status'].value_counts() if 'status' in df.columns else pd.Series({'Unknown': len(df)})
        top_sources = df['source_ip'].value_counts().head(10) if 'source_ip' in df.columns else pd.Series()
        
        # Protocol distribution
        protocol_counts = df['protocol'].value_counts() if 'protocol' in df.columns else pd.Series({'Unknown': len(df)})
        
        # Bytes statistics
        avg_bytes_sent = float(df['bytes_sent'].mean()) if 'bytes_sent' in df.columns else 0.0
        avg_bytes_received = float(df['bytes_received'].mean()) if 'bytes_received' in df.columns else 0.0
        max_bytes_sent = float(df['bytes_sent'].max()) if 'bytes_sent' in df.columns else 0.0
        max_bytes_received = float(df['bytes_received'].max()) if 'bytes_received' in df.columns else 0.0
        
        # Hourly traffic pattern
        try:
            df['hour'] = pd.to_datetime(df['timestamp']).dt.hour
            hourly_traffic = df.groupby('hour').size()
        except:
            hourly_traffic = pd.Series({i: 0 for i in range(24)})
        
        # Generate HTML dashboard from template
        html_content = generate_dashboard_html(
            df=df,
            anomalies=anomalies,
            status_counts=status_counts,
            top_sources=top_sources,
            protocol_counts=protocol_counts,
            avg_bytes_sent=avg_bytes_sent,
            avg_bytes_received=avg_bytes_received,
            max_bytes_sent=max_bytes_sent,
            max_bytes_received=max_bytes_received,
            hourly_traffic=hourly_traffic,
            anomalies_path=anomalies_path,
            result_dir=RESULT_DIR
        )
        
        with open(DASHBOARD_FILE, 'w', encoding='utf-8') as f:
            f.write(html_content)

        # Open dashboard through the web server (not as file://)
        dashboard_url = f'http://localhost:{PORT}/{DASHBOARD_FILE}'
        print(f"✅ Dashboard generated successfully!")
        print(f"🌐 Opening dashboard at: {dashboard_url}")
        webbrowser.open(dashboard_url)
        
    except Exception as e:
        print(f"❌ Error processing CSV: {str(e)}")
        import traceback
        traceback.print_exc()
        raise


# ===========================
# Dashboard HTML Generator
# ===========================
def generate_dashboard_html(df, anomalies, status_counts, top_sources, protocol_counts,
                           avg_bytes_sent, avg_bytes_received, max_bytes_sent, max_bytes_received,
                           hourly_traffic, anomalies_path, result_dir):
    """Generate dashboard HTML from template with data injection"""
    
    # Read template
    template = read_template('dashboard.html')
    if not template:
        raise FileNotFoundError("Dashboard template not found")
    
    # Prepare anomaly table rows
    anomaly_rows = ''
    for idx, (_, row) in enumerate(anomalies.iterrows(), 1):
        # Convert numpy types to native Python types for string formatting
        bytes_sent = int(row["bytes_sent"]) if 'bytes_sent' in row and pd.notna(row["bytes_sent"]) else 0
        bytes_received = int(row["bytes_received"]) if 'bytes_received' in row and pd.notna(row["bytes_received"]) else 0
        
        # Handle status column - may not exist in all datasets
        status_val = row.get('status', 'UNKNOWN')
        status_class = 'status-failed' if status_val == 'FAILED' else 'status-ok'
        
        anomaly_rows += f'''<tr>
            <td>{idx}</td>
            <td>{row.get("timestamp", "N/A")}</td>
            <td>{row.get("source_ip", "N/A")}</td>
            <td>{row.get("destination_ip", "N/A")}</td>
            <td>{row.get("protocol", "N/A")}</td>
            <td>{bytes_sent:,}</td>
            <td>{bytes_received:,}</td>
            <td><span class="status-badge {status_class}">{status_val}</span></td>
        </tr>'''
    
    # Calculate statistics
    total_logs = int(len(df))
    anomaly_count = int(len(anomalies))
    
    # Handle status-based statistics only if status column exists
    if 'status' in df.columns:
        failed_count = int(df['status'].value_counts().get('FAILED', 0))
        success_rate = f"{((df['status'] == 'OK').sum() / len(df) * 100):.1f}%" if len(df) > 0 else "0%"
    else:
        failed_count = 0
        success_rate = "N/A"
    
    # Prepare chart data
    status_data = {
        'labels': [str(label) for label in status_counts.index],
        'datasets': [{
            'data': [int(val) for val in status_counts.values],
            'backgroundColor': ['#10b981', '#ef4444'],
            'borderWidth': 0
        }]
    }
    
    protocol_data = {
        'labels': [str(label) for label in protocol_counts.index],
        'datasets': [{
            'data': [int(val) for val in protocol_counts.values],
            'backgroundColor': ['#3b82f6', '#8b5cf6', '#f59e0b', '#10b981'],
            'borderWidth': 0
        }]
    }
    
    bytes_data = {
        'labels': ['Average', 'Maximum'],
        'datasets': [{
            'label': 'Bytes Sent',
            'data': [float(avg_bytes_sent), float(max_bytes_sent)],
            'backgroundColor': 'rgba(59, 130, 246, 0.8)',
            'borderColor': '#3b82f6',
            'borderWidth': 2
        }, {
            'label': 'Bytes Received',
            'data': [float(avg_bytes_received), float(max_bytes_received)],
            'backgroundColor': 'rgba(139, 92, 246, 0.8)',
            'borderColor': '#8b5cf6',
            'borderWidth': 2
        }]
    }
    
    hourly_data = {
        'labels': [str(h) for h in range(24)],
        'datasets': [{
            'label': 'Traffic Volume',
            'data': [int(hourly_traffic.get(h, 0)) for h in range(24)],
            'borderColor': '#667eea',
            'backgroundColor': 'rgba(102, 126, 234, 0.1)',
            'borderWidth': 3,
            'fill': True,
            'tension': 0.4
        }]
    }
    
    sources_data = {
        'labels': [str(label) for label in top_sources.index],
        'datasets': [{
            'label': 'Connection Count',
            'data': [int(val) for val in top_sources.values],
            'backgroundColor': 'rgba(102, 126, 234, 0.8)',
            'borderColor': '#667eea',
            'borderWidth': 2
        }]
    }
    
    # Replace placeholders in template
    html = template
    html = html.replace('{{TOTAL_LOGS}}', f'{total_logs:,}')
    html = html.replace('{{ANOMALY_COUNT}}', f'{anomaly_count:,}')
    html = html.replace('{{FAILED_COUNT}}', f'{failed_count:,}')
    html = html.replace('{{SUCCESS_RATE}}', success_rate)
    html = html.replace('{{ANOMALY_ROWS}}', anomaly_rows)
    html = html.replace('{{DOWNLOAD_URL}}', anomalies_path)
    
    # Convert chart data to proper JSON format for JavaScript
    html = html.replace('{{STATUS_DATA}}', json.dumps(status_data, cls=NumpyEncoder))
    html = html.replace('{{PROTOCOL_DATA}}', json.dumps(protocol_data, cls=NumpyEncoder))
    html = html.replace('{{BYTES_DATA}}', json.dumps(bytes_data, cls=NumpyEncoder))
    html = html.replace('{{HOURLY_DATA}}', json.dumps(hourly_data, cls=NumpyEncoder))
    html = html.replace('{{SOURCES_DATA}}', json.dumps(sources_data, cls=NumpyEncoder))
    
    return html
class UploadHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        # Serve static files
        if self.path.startswith('/static/'):
            file_path = '.' + self.path
            content, status_code = serve_static_file(file_path)
            
            self.send_response(status_code)
            if file_path.endswith('.css'):
                self.send_header("Content-type", "text/css")
            elif file_path.endswith('.js'):
                self.send_header("Content-type", "application/javascript")
            elif file_path.endswith('.html'):
                self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(content)
            return
        
        # Serve upload page
        if self.path == '/':
            html = read_template('upload.html')
            if html:
                self.send_response(200)
                self.send_header("Content-type", "text/html")
                self.end_headers()
                self.wfile.write(html.encode())
            else:
                self.send_response(500)
                self.end_headers()
                self.wfile.write(b"Template not found")
            return
        
        # Serve generated dashboard
        if self.path == '/dashboard.html':
            if os.path.exists(DASHBOARD_FILE):
                with open(DASHBOARD_FILE, 'r', encoding='utf-8') as f:
                    html = f.read()
                self.send_response(200)
                self.send_header("Content-type", "text/html")
                self.end_headers()
                self.wfile.write(html.encode())
            else:
                self.send_response(404)
                self.end_headers()
                self.wfile.write(b"Dashboard not found. Please upload a CSV file first.")
            return
        
        # Default behavior for other paths (serve files from current directory)
        super().do_GET()

    def do_POST(self):
        if self.path == '/upload':
            try:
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
                        
                        print(f"✅ File uploaded successfully: {filepath}")
                        
                        # Process the CSV file
                        process_csv(filepath)
                        
                        # Serve success page from template
                        success_html = read_template('success.html')
                        if success_html:
                            self.send_response(200)
                            self.send_header("Content-type", "text/html")
                            self.end_headers()
                            self.wfile.write(success_html.encode())
                        else:
                            self.send_response(500)
                            self.end_headers()
                            self.wfile.write(b"Success template not found")
                        return
                
                # No file found in upload
                self.send_response(400)
                self.send_header("Content-type", "text/html")
                self.end_headers()
                self.wfile.write(b"<h3>Error: No file uploaded</h3>")
                
            except ValueError as e:
                # Handle validation errors
                error_msg = str(e)
                print(f"❌ Validation Error: {error_msg}")
                
                # Serve error page from template
                error_html = read_template('error.html')
                if error_html:
                    # Replace placeholders with dynamic content
                    error_html = error_html.replace('{{ERROR_TITLE}}', 'Upload Error')
                    error_html = error_html.replace('{{ERROR_ICON}}', '❌')
                    error_html = error_html.replace('{{ERROR_HEADING}}', 'Upload Failed')
                    error_html = error_html.replace('{{ERROR_SUBTITLE}}', 'We encountered an issue processing your file:')
                    error_html = error_html.replace('{{ERROR_DETAILS_CLASS}}', '')
                    error_html = error_html.replace('{{ERROR_MESSAGE}}', error_msg)
                    
                    # Add tips section
                    tips_section = '''<p><strong>Tips:</strong></p>
                        <ul>
                            <li>Ensure your CSV contains network log data</li>
                            <li>Check that columns include IP addresses, bytes, or status information</li>
                            <li>Verify the file is not corrupted or empty</li>
                        </ul>'''
                    error_html = error_html.replace('{{ERROR_TIPS_SECTION}}', tips_section)
                    error_html = error_html.replace('{{BACK_BUTTON_TEXT}}', '← Try Again')
                    
                    self.send_response(400)
                    self.send_header("Content-type", "text/html")
                    self.end_headers()
                    self.wfile.write(error_html.encode())
                else:
                    self.send_response(500)
                    self.end_headers()
                    self.wfile.write(b"Error template not found")
                
            except Exception as e:
                # Handle any other errors
                error_msg = str(e)
                print(f"❌ Unexpected Error: {error_msg}")
                import traceback
                traceback.print_exc()
                
                # Serve error page from template
                error_html = read_template('error.html')
                if error_html:
                    # Replace placeholders with dynamic content for server error
                    error_html = error_html.replace('{{ERROR_TITLE}}', 'Server Error')
                    error_html = error_html.replace('{{ERROR_ICON}}', '⚠️')
                    error_html = error_html.replace('{{ERROR_HEADING}}', 'Server Error')
                    error_html = error_html.replace('{{ERROR_SUBTITLE}}', 'An unexpected error occurred while processing your file.')
                    error_html = error_html.replace('{{ERROR_DETAILS_CLASS}}', 'technical')
                    error_html = error_html.replace('{{ERROR_MESSAGE}}', error_msg)
                    error_html = error_html.replace('{{ERROR_TIPS_SECTION}}', '')
                    error_html = error_html.replace('{{BACK_BUTTON_TEXT}}', '← Go Back')
                    
                    self.send_response(500)
                    self.send_header("Content-type", "text/html")
                    self.end_headers()
                    self.wfile.write(error_html.encode())
                else:
                    self.send_response(500)
                    self.end_headers()
                    self.wfile.write(b"Error template not found")

# ===========================
# Run Server
# ===========================
with socketserver.TCPServer(("", PORT), UploadHandler) as httpd:
    print(f"🚀 Server running at http://localhost:{PORT}")
    print("Open the link in your browser to upload CSV file.")
    httpd.serve_forever()
