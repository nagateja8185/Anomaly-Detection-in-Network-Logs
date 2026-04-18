# 🔍 Anomaly Detection in Network Logs

> A Python-based web application for detecting anomalies in network traffic logs with an interactive dashboard for visualization and analysis.

---

## 📌 Project Title and Description

**Anomaly Detection in Network Logs** is an intelligent web-based tool that analyzes network traffic CSV files to identify suspicious patterns, failed connections, and unusual data transfers. The application features an interactive dashboard with real-time visualizations, making it easy for network administrators and security analysts to monitor network health and identify potential threats.

### ✅ Key Features

- **📤 CSV Upload Interface** - Simple web interface for uploading network log files
- **🧠 Intelligent Column Detection** - Automatically detects and maps columns from any network log format
- **⚠️ Multi-Criteria Anomaly Detection**:
  - Failed connection detection
  - High traffic volume identification (95th percentile threshold)
  - Unusual data transfer patterns
- **📊 Interactive Dashboard** with comprehensive visualizations:
  - Connection status distribution (doughnut chart)
  - Protocol distribution (pie chart)
  - Bytes sent vs received analysis (bar chart)
  - Hourly traffic patterns (line chart)
  - Top 10 source IPs by activity (horizontal bar chart)
- **🔍 Advanced Anomalies Table** with:
  - Serial numbering
  - Real-time search functionality
  - Column sorting capabilities
  - Pagination (20 records per page)
- **🌓 Theme Toggle** - Switch between light and dark modes
- **📱 Responsive Design** - Works seamlessly on desktop and mobile devices
- **⬇️ Export Capabilities** - Download detected anomalies as CSV
- **🏗️ Clean Architecture** - Separated templates, CSS, and JavaScript files

---

## 📚 Table of Contents

- [Project Title and Description](#-project-title-and-description)
- [Table of Contents](#-table-of-contents)
- [Installation Instructions](#-installation-instructions)
- [Usage Instructions](#-usage-instructions)
- [Contributing Guidelines](#-contributing-guidelines)
- [License](#-license)
- [Credits and Acknowledgments](#-credits-and-acknowledgments)
- [Contact Information](#-contact-information)
- [Project Status](#-project-status)
- [Known Issues or Limitations](#-known-issues-or-limitations)

---

## 🛠️ Installation Instructions

### Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.7 or higher** - [Download Python](https://www.python.org/downloads/)
- **pip** - Python package installer (usually included with Python)
- **Web Browser** - Chrome, Firefox, Safari, or Edge

### Step 1: Clone or Download the Project

```bash
# If using Git
git clone https://github.com/nagateja8185/Anomaly-Detection-in-Network-Logs.git
cd Anomaly-Detection-in-Network-Logs

# Or download and extract the ZIP file
```

### Step 2: Install Dependencies

Open your terminal or command prompt and navigate to the project directory:

```bash
# Windows (Command Prompt)
cd C:\Users\YourUsername\Desktop\Projects\Anomaly-Detection-in-Network-Logs

# Windows (PowerShell)
cd C:\Users\YourUsername\Desktop\Projects\Anomaly-Detection-in-Network-Logs

# macOS/Linux
cd /path/to/Anomaly-Detection-in-Network-Logs
```

Install the required Python packages:

```bash
pip install pandas numpy
```

**Required Packages:**
- `pandas` - Data manipulation and analysis
- `numpy` - Numerical computing support

---

## 🚀 Usage Instructions

### Quick Start

1. **Start the Server**
   ```bash
   python dashboard_server.py
   ```
   
   You should see:
   ```
   🚀 Server running at http://localhost:8000
   Open the link in your browser to upload CSV file.
   ```

2. **Access the Web Interface**
   - Open your browser
   - Navigate to: `http://localhost:8000`

3. **Upload Your CSV File**
   - Click **Choose File**
   - Select your network log CSV file
   - Click **Upload & Analyze**

4. **Explore the Dashboard**
   - View summary statistics
   - Analyze interactive charts
   - Search and filter anomalies
   - Download results as CSV

### Supported CSV Formats

The application intelligently detects various column naming conventions:

**Standard Format:**
```csv
timestamp,source_ip,destination_ip,protocol,bytes_sent,bytes_received,status
2025-10-21 12:00:00,192.168.1.2,10.0.0.5,TCP,1200,1500,OK
2025-10-21 12:00:01,192.168.1.3,10.0.0.8,TCP,5000,200,FAILED
```

**Alternative Column Names Supported:**
- **Timestamp:** `time`, `date`, `datetime`, `start_time`
- **Source IP:** `src_ip`, `src`, `source`, `client_ip`
- **Destination IP:** `dst_ip`, `dest_ip`, `destination`, `server_ip`
- **Protocol:** `proto`, `protocol_type`, `transport`
- **Bytes Sent:** `src_bytes`, `sent_bytes`, `out_bytes`, `tx_bytes`
- **Bytes Received:** `dst_bytes`, `recv_bytes`, `in_bytes`, `rx_bytes`
- **Status:** `state`, `connection_status`, `result`, `outcome`

### Dashboard Features

**Statistics Cards:**
- Total Logs Processed
- Anomalies Detected
- Failed Connections
- Success Rate

**Interactive Charts:**
- Connection Status Distribution
- Protocol Distribution
- Bytes Sent vs Received
- Hourly Traffic Patterns
- Top 10 Source IPs

**Anomalies Table:**
- Click column headers to sort
- Use search box to filter
- Navigate through pages
- Download as CSV

---

## 🤝 Contributing Guidelines

We welcome contributions to improve this project! Here's how you can help:

### How to Contribute

1. **Fork the Repository**
   - Click the "Fork" button on GitHub
   - Clone your fork locally

2. **Create a Feature Branch**
   ```bash
   git checkout -b feature/AmazingFeature
   ```

3. **Make Your Changes**
   - Follow the existing code style
   - Add comments for complex logic
   - Test your changes thoroughly

4. **Commit Your Changes**
   ```bash
   git commit -m 'Add some AmazingFeature'
   ```

5. **Push to the Branch**
   ```bash
   git push origin feature/AmazingFeature
   ```

6. **Open a Pull Request**
   - Describe your changes in detail
   - Reference any related issues

### Code Standards

- Use meaningful variable and function names
- Add comments for complex logic
- Follow PEP 8 style guide for Python code
- Test your changes before submitting

### Reporting Issues

Found a bug or have a feature request? Please create an issue with:
- Clear description of the problem
- Steps to reproduce
- Expected behavior
- Screenshots (if applicable)

---

## 📄 License

This project is licensed under the MIT License - see below for details:

```
MIT License

Copyright (c) 2025 Nagateja Goud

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

## 🙏 Credits and Acknowledgments

### Built With

- **Python 3** - Core programming language
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computing
- **Chart.js** - Interactive chart visualizations
- **HTML/CSS/JavaScript** - Frontend development

### Libraries and Frameworks

| Library | Purpose |
|---------|---------|
| pandas | CSV parsing and data analysis |
| numpy | Numerical operations and type handling |
| Chart.js | Dashboard visualizations |
| http.server | Built-in Python web server |

### Inspiration

This project was inspired by the need for accessible network monitoring tools that can quickly identify anomalies without requiring complex setup or expensive software.

---

## 📧 Contact Information

**Project Creator:** Nagateja Goud

- **GitHub:** [@nagateja8185](https://github.com/nagateja8185)
- **Project Link:** [https://github.com/nagateja8185/Anomaly-Detection-in-Network-Logs](https://github.com/nagateja8185/Anomaly-Detection-in-Network-Logs)

### Support

If you find this project helpful, please consider:
- ⭐ Starring the repository
- 🐛 Reporting bugs
- 💡 Suggesting new features
- 📢 Sharing with others

---

## 📊 Project Status

**Current Version:** 1.0.0  
**Status:** ✅ Active Development  
**Last Updated:** April 2025

### Recent Updates

- ✅ Intelligent column detection for various CSV formats
- ✅ Interactive dashboard with Chart.js visualizations
- ✅ Light/Dark theme toggle
- ✅ Searchable and sortable anomalies table
- ✅ Pagination for large datasets
- ✅ Serial numbering in anomalies table
- ✅ Clean code architecture with separated templates, CSS, and JavaScript

### Roadmap

- [ ] Real-time data streaming support
- [ ] Machine learning-based anomaly detection
- [ ] Export to multiple formats (PDF, Excel)
- [ ] User authentication and multi-user support
- [ ] API endpoints for programmatic access
- [ ] Docker containerization
- [ ] Automated testing suite

---

## ⚠️ Known Issues or Limitations

### Current Limitations

1. **File Size**
   - Very large CSV files (>100MB) may take longer to process
   - Consider sampling or filtering data before upload

2. **Browser Compatibility**
   - Best experience with Chrome, Firefox, or Edge
   - Some visual features may vary on older browsers

3. **Single User**
   - Currently supports one user at a time
   - No session management or user authentication

4. **Memory Usage**
   - Entire dataset is loaded into memory
   - May impact performance on systems with limited RAM

5. **Real-time Processing**
   - Does not support live data streams
   - Requires manual CSV upload for analysis

### Workarounds

- For large files, consider preprocessing to filter relevant time periods
- Use modern browsers for best dashboard experience
- Restart the server between processing multiple files if experiencing memory issues

### Reporting New Issues

If you encounter any bugs or limitations not listed here, please:
1. Check existing issues on GitHub
2. Create a new issue with detailed information
3. Include sample data (if possible) to reproduce the issue

---

## 📁 Project Structure

```
Anomaly-Detection-in-Network-Logs/
├── data/                          # Input CSV files
│   ├── Network_anomaly_data.csv
│   └── network_log.csv
├── results/                       # Analysis outputs
│   └── anomalies.csv
├── templates/                     # HTML templates
│   ├── dashboard.html             # Dashboard template
│   ├── upload.html                # Upload page template
│   ├── success.html               # Success page template
│   └── error.html                 # Error page template
├── static/                        # Web assets
│   ├── css/
│   │   ├── dashboard.css          # Dashboard styles
│   │   ├── upload.css             # Upload page styles
│   │   └── pages.css              # Common page styles
│   └── js/
│       ├── dashboard.js           # Dashboard interactivity
│       └── upload.js              # Upload page scripts
├── .gitignore                     # Git ignore rules
├── dashboard_server.py            # Main Python server
└── README.md                      # Project documentation
```

---

<p align="center">
  <strong>Made with ❤️ by Nagateja Goud</strong>
</p>

