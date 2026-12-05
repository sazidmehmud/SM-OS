import http.server
import socketserver
import json
import subprocess
import os

PORT = 8080

class Handler(http.server.SimpleHTTPRequestHandler):
    def do_POST(self):
        if self.path == '/api/install':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data)
            app_id = data.get('app_id')
            
            print(f"\n[SM OS] Installing: {app_id}...")
            
            try:
                process = subprocess.Popen(['pkg', 'install', app_id, '-y'], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                output, error = process.communicate()
                
                if process.returncode == 0:
                    self.send_response(200)
                    self.send_header('Content-type', 'application/json')
                    self.end_headers()
                    self.wfile.write(json.dumps({"status": "success", "message": f"{app_id} installed!"}).encode())
                else:
                    raise Exception(error.decode())
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({"status": "error", "message": str(e)}).encode())

os.chdir(os.path.join(os.path.dirname(__file__), 'desktop'))

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"SM OS Server started at http://localhost:{PORT}")
    httpd.serve_forever()
