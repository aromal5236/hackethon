import os
from http.server import HTTPServer, SimpleHTTPRequestHandler

class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/' or not self.path.endswith('.html'):
            self.path = '/public/index.html'
        return super().do_GET()

port = int(os.environ.get("PORT", 8080))
print(f"Serving on port {port}")
HTTPServer(("", port), Handler).serve_forever()
