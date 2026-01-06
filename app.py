<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>LabFlow - Smart Inventory</title>
  <script src="https://unpkg.com/lucide@latest"></script>
  <style>
    :root {
      /* Palette yang lebih deep */
      --primary: #8b5e3c;
      --primary-dark: #63442d;
      --accent: #4a7c59;
      --bg-gradient: linear-gradient(135deg, #f5f2e7 0%, #e6dfcf 100%);
      --glass: rgba(255, 255, 255, 0.8);
      --text: #2c241e;
      --border: rgba(139, 94, 60, 0.2);
    }

    * { box-sizing: border-box; }
    
    body {
      margin: 0;
      min-height: 100vh;
      background: var(--bg-gradient);
      font-family: 'Plus Jakarta Sans', sans-serif;
      color: var(--text);
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 20px;
    }

    /* Background Decoration agar tidak kosong */
    body::before {
      content: "";
      position: fixed;
      top: -10%; left: -10%;
      width: 40%; height: 40%;
      background: radial-gradient(circle, rgba(139, 94, 60, 0.1) 0%, transparent 70%);
      z-index: -1;
    }

    .main-wrapper {
      width: 100%;
      max-width: 1100px;
      display: grid;
      grid-template-columns: 350px 1fr;
      gap: 20px;
    }

    /* Sidebar / Form Area */
    .sidebar {
      background: var(--glass);
      backdrop-filter: blur(10px);
      border: 1px solid var(--border);
      border-radius: 24px;
      padding: 32px;
      box-shadow: 0 8px 32px rgba(0,0,0,0.05);
    }

    /* Inventory Area */
    .inventory-section {
      background: #ffffff;
      border-radius: 24px;
      padding: 32px;
      border: 1px solid var(--border);
      box-shadow: 0 8px 32px rgba(0,0,0,0.08);
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 12px;
      margin-bottom: 30px;
      color: var(--primary);
    }

    .brand h2 { margin: 0; font-size: 22px; letter-spacing: -0.5px; }

    /* Input Styling */
    .input-group { margin-bottom: 20px; }
    .input-group label {
      display: block;
      font-size: 12px;
      text-transform: uppercase;
      letter-spacing: 1px;
      font-weight: 700;
      margin-bottom: 8px;
      color: var(--primary);
    }

    input, select {
      width: 100%;
      padding: 14px;
      background: rgba(255,255,255,0.5);
      border: 1px solid var(--border);
      border-radius: 12px;
      font-size: 14px;
      transition: 0.3s;
    }

    input:focus {
      background: white;
      border-color: var(--primary);
      outline: none;
      box-shadow: 0 0 0 4px rgba(139, 94, 60, 0.1);
    }

    /* Grid Tools */
    .tool-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(180px, 1fr));
      gap: 16px;
      margin-top: 20px;
    }

    .tool-card {
      border: 1px solid #eee;
      border-radius: 18px;
      padding: 16px;
      text-align: center;
      transition: 0.3s;
      cursor: pointer;
      position: relative;
      background: #fcfcfc;
    }

    .tool-card:hover {
      border-color: var(--primary);
      transform: translateY(-5px);
      box-shadow: 0 10px 20px rgba(0,0,0,0.05);
    }

    .tool-card input[type="checkbox"] {
      position: absolute;
      top: 12px; right: 12px;
      width: 18px; height: 18px;
    }

    .tool-icon-circle {
      width: 50px; height: 50px;
      background: var(--bg-gradient);
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      margin: 0 auto 12px;
      color: var(--primary);
    }

    .tool-name { font-weight: 700; font-size: 14px; margin-bottom: 4px; }
    .tool-stock { font-size: 12px; color: var(--accent); font-weight: 600; }

    /* Floating Submit Button */
    .submit-bar {
      margin-top: 30px;
      padding-top: 20px;
      border-top: 2px dashed #eee;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }

    .btn-submit {
      background: var(--primary);
      color: white;
      padding: 16px 32px;
      border-radius: 14px;
      border: none;
      font-weight: 700;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 10px;
      transition: 0.3s;
    }

    .btn-submit:hover { background: var(--primary-dark); box-shadow: 0 8px 20px rgba(139, 94, 60, 0.3); }

    @media (max-width: 900px) {
      .main-wrapper { grid-template-columns: 1fr; }
      body { padding: 10px; }
    }
  </style>
</head>
<body>

<div class="main-wrapper">
  <aside class="sidebar">
    <div class="brand">
      <i data-lucide="flask-conical" size="32"></i>
      <h2>LabFlow.</h2>
    </div>
    
    <div class="input-group">
      <label>Nama Peminjam</label>
      <input type="text" placeholder="Andi Wijaya">
    </div>
    <div class="input-group">
      <label>Kelompok</label>
      <input type="text" placeholder="Kelompok 02">
    </div>
    <div class="input-group">
      <label>Pilih Loker</label>
      <select>
        <option>Loker Utama (Lantai 1)</option>
        <option selected>Loker Kimia (Loker 2)</option>
        <option>Loker Biologi (Loker 5)</option>
      </select>
    </div>
    <div class="input-group">
      <label>Tanggal Pinjam</label>
      <input type="date">
    </div>

    <p style="font-size: 12px; color: #888; margin-top: 40px;">
      * Pastikan alat dikembalikan dalam keadaan bersih dan tidak pecah.
    </p>
  </aside>

  <main class="inventory-section">
    <div style="display: flex; justify-content: space-between; align-items: center;">
      <h3 style="margin: 0; font-size: 20px;">Pilih Alat Laboratorium</h3>
      <span style="background: #f0fdf4; color: #166534; padding: 6px 12px; border-radius: 8px; font-size: 12px; font-weight: 700;">
        12 Alat Tersedia
      </span>
    </div>

    <div class="tool-grid">
      <label class="tool-card">
        <input type="checkbox">
        <div class="tool-icon-circle"><i data-lucide="beaker"></i></div>
        <div class="tool-name">Gelas Beaker</div>
        <div class="tool-stock">Stok: 5</div>
      </label>

      <label class="tool-card">
        <input type="checkbox">
        <div class="tool-icon-circle"><i data-lucide="thermometer"></i></div>
        <div class="tool-name">Termometer</div>
        <div class="tool-stock">Stok: 2</div>
      </label>

      <label class="tool-card">
        <input type="checkbox">
        <div class="tool-icon-circle"><i data-lucide="microscope"></i></div>
        <div class="tool-name">Mikroskop</div>
        <div class="tool-stock">Stok: 1</div>
      </label>

      <label class="tool-card">
        <input type="checkbox">
        <div class="tool-icon-circle"><i data-lucide="pipette"></i></div>
        <div class="tool-name">Pipet Tetes</div>
        <div class="tool-stock">Stok: 20</div>
      </label>

      <label class="tool-card">
        <input type="checkbox">
        <div class="tool-icon-circle"><i data-lucide="test-tube-2"></i></div>
        <div class="tool-name">Tabung Reaksi</div>
        <div class="tool-stock">Stok: 15</div>
      </label>
    </div>

    <div class="submit-bar">
      <div>
        <span style="display: block; font-size: 12px; color: #888;">Alat dipilih</span>
        <strong id="count">0 Alat</strong>
      </div>
      <button class="btn-submit">
        Selesaikan Peminjaman <i data-lucide="arrow-right"></i>
      </button>
    </div>
  </main>
</div>

<script>
  lucide.createIcons();

  // Simple script untuk hitung alat yang dipilih
  const checkboxes = document.querySelectorAll('input[type="checkbox"]');
  const countDisplay = document.getElementById('count');

  checkboxes.forEach(cb => {
    cb.addEventListener('change', () => {
      const checkedCount = document.querySelectorAll('input[type="checkbox"]:checked').length;
      countDisplay.innerText = checkedCount + " Alat";
    });
  });
</script>

</body>
</html>
