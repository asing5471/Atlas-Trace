# src/atlastrace/dashboard/server.py
"""
Lightweight dashboard server for AtlasTrace.
Exposes a REST API for frontend consumption.
"""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from atlastrace.dashboard.api import dashboard_api

class DashboardRequestHandler(BaseHTTPRequestHandler):
    def _set_headers(self, status=200):
        self.send_response(status)
        self.send_header('Content-type', 'application/json')
        self.end_headers()

    def do_GET(self):
        if self.path == "/assets":
            data = dashboard_api.get_assets()
        elif self.path == "/topology":
            data = dashboard_api.get_topology()
        elif self.path == "/scores":
            data = dashboard_api.get_scores()
        else:
            self._set_headers(404)
            self.wfile.write(json.dumps({"error": "Not found"}).encode())
            return

        self._set_headers()
        self.wfile.write(json.dumps(data).encode())

def run_dashboard(host="0.0.0.0", port=8765):
    """
    Start the dashboard HTTP server.
    """
    server_address = (host, port)
    httpd = HTTPServer(server_address, DashboardRequestHandler)
    print(f"AtlasTrace dashboard running at http://{host}:{port}")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("Shutting down dashboard server...")
        httpd.server_close()
