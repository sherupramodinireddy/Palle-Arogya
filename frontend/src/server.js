import { resolve } from 'path';
import { existsSync } from 'fs';

const port = process.env.PORT || 3000;
const backendUrl = process.env.BACKEND_URL || 'http://localhost:8000';

// In production, serve from dist; in dev, serve from current directory
const root = existsSync('./dist') ? './dist' : '.';

const mimeTypes = {
  '.html': 'text/html',
  '.js': 'application/javascript',
  '.css': 'text/css',
  '.json': 'application/json',
  '.png': 'image/png',
  '.svg': 'image/svg+xml',
};

function getMimeType(path) {
  const ext = path.substring(path.lastIndexOf('.'));
  return mimeTypes[ext] || 'application/octet-stream';
}

Bun.serve({
  port,
  fetch(req) {
    const url = new URL(req.url);
    
    // Proxy API requests to backend
    if (url.pathname.startsWith('/api')) {
      const backendReqUrl = new URL(url.pathname + url.search, backendUrl);
      return fetch(new Request(backendReqUrl, {
        method: req.method,
        headers: req.headers,
        body: req.body,
      }));
    }
    
    let pathname = url.pathname === '/' ? '/index.html' : url.pathname;
    const filePath = resolve(root, pathname.slice(1));
    
    try {
      if (existsSync(filePath)) {
        return new Response(Bun.file(filePath), {
          headers: {
            'Content-Type': getMimeType(filePath),
            'Access-Control-Allow-Origin': '*',
          },
        });
      }
      // Serve index.html for SPA routing
      if (pathname !== '/index.html') {
        const indexPath = resolve(root, 'index.html');
        if (existsSync(indexPath)) {
          return new Response(Bun.file(indexPath), {
            headers: {
              'Content-Type': 'text/html',
              'Access-Control-Allow-Origin': '*',
            },
          });
        }
      }
      return new Response('Not found', { status: 404 });
    } catch (error) {
      return new Response('Server error', { status: 500 });
    }
  },
});

console.log(`Frontend server running on http://localhost:${port}`);
