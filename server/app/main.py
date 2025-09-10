from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from app.routers import items, users
from app.internal import admin

app = FastAPI()

# Include your routers
app.include_router(items.router, prefix="/items", tags=["Items"])
app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(admin.router, prefix="/admin", tags=["Admin"])

# Root route (homepage)
@app.get("/", response_class=HTMLResponse)
async def read_root():
    return """
    <html>
        <head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Data Download Duplication Alert System</title>
  <style>
    body {
      font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
      background: linear-gradient(to right, #0f2027, #203a43, #2c5364);
      margin: 0;
      padding: 0;
      color: #f0f0f0;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: flex-start;
      min-height: 100vh;
    }

    header {
      padding: 40px 0 10px 0;
      text-align: center;
    }

    h1 {
      font-size: 2.8rem;
      margin-bottom: 10px;
      color: #4fc3f7;
    }

    p {
      font-size: 1.1rem;
      max-width: 600px;
      margin: 0 auto 30px;
      text-align: center;
      color: #d0d0d0;
    }

    ul {
      list-style-type: none;
      padding: 0;
      display: flex;
      flex-direction: column;
      gap: 15px;
    }

    li {
      display: flex;
      justify-content: center;
    }

    button {
      background-color: #4fc3f7;
      color: #1b1b1b;
      border: none;
      padding: 12px 28px;
      font-size: 1rem;
      border-radius: 6px;
      cursor: pointer;
      transition: 0.3s ease;
      box-shadow: 0 4px 12px rgba(0,0,0,0.2);
    }

    button:hover {
      background-color: #03a9f4;
    }

    footer {
      margin-top: auto;
      padding: 20px;
      text-align: center;
      font-size: 0.9rem;
      color: #aaa;
    }
  </style>
</head>
<body>
  <header>
    <h1>📁 Data Download Duplication Alert System</h1>
    <p>
      Prevent redundant data downloads and get real-time alerts on duplicate entries. Keep your storage clean and optimized.
    </p>
  </header>

  <ul>
    <li><button onclick="navigate('/docs')">📖 API Docs (Swagger UI)</button></li>
    <li><button onclick="navigate('/check-downloads')">🔍 Check Downloads</button></li>
    <li><button onclick="navigate('/alerts')">🚨 View Alerts</button></li>
    <li><button onclick="navigate('/admin')">🛠 Admin Panel</button></li>
  </ul>

  <footer>
    &copy; 2025 - Smart Data Alert System | All rights reserved.
  </footer>

  <script>
    function navigate(path) {
      console.log(`Navigating to ${path}`);
      window.location.href = path;
    }
  </script>
</body>
    </html>
    """

