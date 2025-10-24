# Anomaly-Detection-in-Network-Logs

## Overview
The **Anomaly-Detection-in-Network-Logs** project is a Python-based tool that allows you to:

- Upload network log CSV files
- Detect anomalies in network traffic
- Visualize connection status and bytes sent/received
- Download anomaly reports
- View data in a clean, interactive dashboard with light/dark theme toggle

This project is designed for network monitoring, detecting unusual patterns, and gaining insights into network activity.

---

## Features

- **CSV Upload:** Upload network log CSV files via a simple web interface.
- **Anomaly Detection:** Detects:
  - Failed connections (`status == FAILED`)
  - Unusually high traffic (`bytes_sent` or `bytes_received` above the 95th percentile)
- **Interactive Dashboard:**
  - Summary of total logs and anomalies
  - Failed vs Successful connections chart
  - Bytes sent/received distribution histogram
  - Searchable and filterable anomalies table
- **Downloadable Results:** Export anomalies as CSV
- **Theme Toggle:** Switch between Light and Dark modes

---

## Project Structure

```
Anomaly-Detection-in-Network-Logs/
├─ data/
│   └─ network_log.csv          # Input CSV file
├─ results/
│   ├─ anomalies.csv            # Detected anomalies
│   ├─ bytes_distribution.png   # Histogram chart
│   └─ failed_vs_success.png    # Connection status chart
├─ dashboard_server.py          # Main Python script (upload + dashboard)
└─ dashboard.html               # Generated dashboard HTML
```

---

## Requirements

- Python 3.x
- Pandas
- Matplotlib
- Web browser (for dashboard)

Install dependencies using:

```bash
pip install pandas matplotlib
```

---

## Step-by-Step Guide to Run the Project

### 1. Open Terminal or PowerShell
Navigate to your project folder:

```powershell
cd C:\Anomaly-Detection-in-Network-Logs
```

### 2. Run the Dashboard Server
Execute the Python script:

```powershell
python dashboard_server.py
```

- The terminal will show a message like:

```
🚀 Server running at http://localhost:8000
Open the link in your browser to upload CSV file.
```

### 3. Open the Dashboard in Browser
- Open your browser and go to `http://localhost:8000`
- You will see a file upload page.

### 4. Upload Network Log CSV
- Click **Choose File** and select your `network_log.csv`.
- Click **Upload & Analyze**.
- The dashboard will automatically generate:
  - Summary stats
  - Charts
  - Anomalies table
- It will also open the interactive HTML dashboard in your browser.

### 5. Explore the Dashboard
- **Summary Card:** Total logs, anomalies, failed connections, top 5 source IPs.
- **Charts:** 
  - Failed vs Successful connections
  - Bytes Sent/Received distribution
- **Anomalies Table:** Search or filter entries.
- **Download:** Click the **⬇ Download Anomalies CSV** button to save anomalies.

### 6. Upload Another File
- Click **🔄 Re-upload Another File** to process a new CSV.

---

## Sample CSV Format

```csv
timestamp,source_ip,destination_ip,protocol,bytes_sent,bytes_received,status
2025-10-21 12:00:00,192.168.1.2,10.0.0.5,TCP,1200,1500,OK
2025-10-21 12:00:01,192.168.1.3,10.0.0.8,TCP,5000,200,OK
2025-10-21 12:00:02,192.168.1.4,10.0.0.6,UDP,100,300,FAILED
2025-10-21 12:00:03,192.168.1.2,10.0.0.5,TCP,2500,1200,OK
2025-10-21 12:00:04,192.168.1.5,10.0.0.9,UDP,9000,1000,FAILED
```

---

## Optional: Clean up results folder
The `results/` folder contains generated charts and anomaly CSVs. You can delete its contents to reset before uploading a new file.

---

## License

This project is licensed under the MIT License.

```
MIT License

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## Author

**Nagateja Goud**  
[GitHub Profile](https://github.com/nagateja8185)

