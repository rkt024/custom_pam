"""
Vercel Serverless entry point for DOLMA Portal (Streamlit app).

NOTE: Streamlit is a long-running server with WebSocket connections.
Vercel serverless functions have a 10s timeout (free) / 60s (Pro).
This means the Streamlit app will NOT work reliably on Vercel.

RECOMMENDED ALTERNATIVES:
  1. Streamlit Community Cloud (free) - https://streamlit.io/cloud
  2. Render.com (free tier) - supports long-running Python servers
  3. Railway.app - simple Python deployment

This file provides a health-check endpoint and returns an HTML
page that explains the situation and links to the running app
if hosted elsewhere.
"""
from http.server import BaseHTTPRequestHandler
import json


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()

        html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>DOLMA Office Portal</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 50%, #0f0f23 100%);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            color: #e0e0e0;
        }
        .container {
            max-width: 640px;
            padding: 48px 40px;
            background: rgba(255,255,255,0.05);
            border-radius: 16px;
            border: 1px solid rgba(255,255,255,0.1);
            backdrop-filter: blur(10px);
            text-align: center;
        }
        .logo { font-size: 64px; margin-bottom: 16px; }
        h1 { font-size: 28px; margin-bottom: 8px; color: #fff; }
        .subtitle { color: #888; margin-bottom: 32px; font-size: 15px; }
        .warning {
            background: rgba(255, 165, 0, 0.1);
            border: 1px solid rgba(255, 165, 0, 0.3);
            border-radius: 8px;
            padding: 16px 20px;
            margin-bottom: 24px;
            text-align: left;
            font-size: 14px;
            line-height: 1.6;
        }
        .warning strong { color: #ffaa44; }
        .options {
            display: grid;
            gap: 12px;
            margin-top: 24px;
        }
        .option {
            display: flex;
            align-items: center;
            gap: 12px;
            padding: 14px 18px;
            background: rgba(255,255,255,0.05);
            border: 1px solid rgba(255,255,255,0.1);
            border-radius: 10px;
            text-align: left;
            text-decoration: none;
            color: #e0e0e0;
            transition: all 0.2s;
        }
        .option:hover {
            background: rgba(255,255,255,0.1);
            border-color: rgba(31, 119, 180, 0.5);
            transform: translateY(-1px);
        }
        .option-icon { font-size: 24px; }
        .option-title { font-weight: 600; color: #fff; font-size: 15px; }
        .option-desc { font-size: 13px; color: #888; margin-top: 2px; }
        .badge {
            display: inline-block;
            padding: 2px 8px;
            border-radius: 4px;
            font-size: 11px;
            font-weight: 600;
            margin-left: 6px;
        }
        .badge-free { background: rgba(46, 204, 113, 0.2); color: #2ecc71; }
        .badge-rec { background: rgba(31, 119, 180, 0.2); color: #6bb5e0; }
    </style>
</head>
<body>
    <div class="container">
        <div class="logo">🏛️</div>
        <h1>DOLMA Office Portal</h1>
        <p class="subtitle">Department of Land Management and Archive</p>

        <div class="warning">
            <strong>⚠️ Streamlit apps require persistent server processes</strong><br>
            Vercel uses serverless functions with a 10-second timeout (60s on Pro).
            Streamlit needs a long-running server with WebSocket connections,
            which is incompatible with Vercel's architecture.
            <br><br>
            <strong>Deploy to one of these platforms instead:</strong>
        </div>

        <div class="options">
            <a href="https://streamlit.io/cloud" class="option" target="_blank">
                <span class="option-icon">☁️</span>
                <div>
                    <div class="option-title">Streamlit Community Cloud <span class="badge badge-free">FREE</span> <span class="badge badge-rec">RECOMMENDED</span></div>
                    <div class="option-desc">Purpose-built for Streamlit. One-click deploy from GitHub.</div>
                </div>
            </a>
            <a href="https://render.com" class="option" target="_blank">
                <span class="option-icon">🚀</span>
                <div>
                    <div class="option-title">Render <span class="badge badge-free">FREE TIER</span></div>
                    <div class="option-desc">Supports long-running Python servers with WebSocket.</div>
                </div>
            </a>
            <a href="https://railway.app" class="option" target="_blank">
                <span class="option-icon">🚂</span>
                <div>
                    <div class="option-title">Railway <span class="badge badge-free">FREE TIER</span></div>
                    <div class="option-desc">Simple Python deployment with persistent processes.</div>
                </div>
            </a>
        </div>
    </div>
</body>
</html>"""
        self.wfile.write(html.encode("utf-8"))

    def do_POST(self):
        self.do_GET()
