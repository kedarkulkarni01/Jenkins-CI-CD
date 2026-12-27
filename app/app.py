from http.server import BaseHTTPRequestHandler, HTTPServer


def response_for_path(path):
    if path == "/health":
        return 200, "application/json", b'{"status":"ok"}'
    return 200, "text/plain; charset=utf-8", b"Jenkins CI/CD demo is running"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, content_type, body = response_for_path(self.path)
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
