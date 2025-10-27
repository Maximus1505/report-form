// script.js - logic for QR, URL params, and sending to Google Apps Script
const SCRIPT_URL = "PASTE_YOUR_GOOGLE_SCRIPT_URL_HERE"; // <-- replace after you deploy Apps Script

// helper to set today's date
document.getElementById('dateField').value = new Date().toISOString().split('T')[0];

// parse URL parameters and fill fields
function fillFromUrlParams(){
  const params = new URLSearchParams(window.location.search);
  for (const [key, value] of params.entries()){
    const input = document.querySelector(`[name="${key}"]`);
    if (input) input.value = decodeURIComponent(value);
  }
}
fillFromUrlParams();

// try to parse QR content as JSON and fill fields, or if it's a URL - parse its params
function handleDecodedText(decodedText){
  // If decodedText looks like a URL to this page with params
  try {
    const url = new URL(decodedText);
    // fill from params if present
    const params = url.searchParams;
    for (const [k,v] of params.entries()){
      const input = document.querySelector(`[name="${k}"]`);
      if (input) input.value = decodeURIComponent(v);
    }
    if (Array.from(params).length > 0){
      showStatus("Данные загружены из ссылки.");
      return;
    }
  } catch (e){ /* not a URL */ }

  // Try JSON
  try {
    const data = JSON.parse(decodedText);
    for (const k in data){
      const input = document.querySelector(`[name="${k}"]`);
      if (input) input.value = data[k];
    }
    showStatus("Данные загружены из QR (JSON).");
    return;
  } catch(e){
    // not JSON
  }

  showStatus("QR считан, но формат не распознан.", true);
}

// calculate total output if possible
function calcOutput(){
  const qty = Number(document.querySelector('[name="quantity"]').value) || 0;
  const norm = Number(document.querySelector('[name="time_norm"]').value) || 0;
  const out = (qty && norm) ? (qty * norm) : "";
  return out;
}

// status helper
function showStatus(msg, isError=false){
  const st = document.getElementById('status');
  st.innerText = msg;
  st.style.color = isError ? 'red' : 'green';
  setTimeout(()=>{ st.innerText = ''; }, 4000);
}

// initialize html5-qrcode scanner
const html5QrCode = new Html5Qrcode("qr-reader");
const qrConfig = { fps: 10, qrbox: 250 };
function startScanner(){
  Html5Qrcode.getCameras().then(cameras => {
    if (cameras && cameras.length){
      // prefer back camera
      let backCamera = cameras.find(c=>/back|rear|environment/i.test(c.label)) || cameras[0];
      const cameraId = backCamera.id;
      html5QrCode.start({ deviceId: {exact: cameraId} }, qrConfig, (decodedText, decodedResult) => {
        handleDecodedText(decodedText);
      }).catch(err => {
        console.error("scan start error", err);
        showStatus("Не удалось запустить камеру: " + err, true);
      });
    } else {
      showStatus("Камера не найдена", true);
    }
  }).catch(err => {
    console.error(err);
    showStatus("Ошибка доступа к камере: " + err, true);
  });
}
startScanner();

// form submit - send to Google Apps Script
document.getElementById('reportForm').addEventListener('submit', e => {
  e.preventDefault();
  const form = new FormData(e.target);
  // compute output
  const total = calcOutput();

  const payload = {
    'date': form.get('date') || new Date().toISOString().split('T')[0],
    'order_number': form.get('order_number') || '',
    'executor': form.get('executor') || '',
    'work_center': form.get('work_center') || '',
    'code': form.get('code') || '',
    'part_name': form.get('part_name') || '',
    'operation': form.get('operation') || '',
    'quantity': form.get('quantity') || '',
    'ml_number': form.get('ml_number') || '',
    'time_norm': form.get('time_norm') || '',
    'total_output': total || ''
  };

  if (!SCRIPT_URL || SCRIPT_URL.includes("PASTE_YOUR_GOOGLE_SCRIPT_URL_HERE")){
    alert("Вставьте URL Google Apps Script в script.js (переменная SCRIPT_URL).");
    return;
  }

  fetch(SCRIPT_URL, {
    method: 'POST',
    body: JSON.stringify(payload),
    headers: {'Content-Type': 'application/json'}
  }).then(r => r.json())
  .then(res => {
    if (res.result === 'success') {
      showStatus("Отчёт отправлен ✅");
      document.getElementById('reportForm').reset();
      document.getElementById('dateField').value = new Date().toISOString().split('T')[0];
    } else {
      showStatus("Ошибка при сохранении: " + (res.message || JSON.stringify(res)), true);
    }
  }).catch(err => {
    console.error(err);
    showStatus("Ошибка отправки: " + err, true);
  });
});