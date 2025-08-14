document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('shorten-form');
    const input = document.getElementById('url-input');
    const resultBox = document.getElementById('result');
    const out = document.getElementById('short-output');
    const copyBtn = document.getElementById('copy-btn');
  
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const url = input.value.trim();
      if (!url) return alert('Please paste a URL.');
  
      // POST to backend
      try {
        const res = await fetch('/shorten', {
          method: 'POST',
          headers: {'Content-Type': 'application/json'},
          body: JSON.stringify({ url })
        });
        const data = await res.json();
        if (!res.ok) {
          alert(data.error || 'Something went wrong.');
          return;
        }
        out.textContent = data.short_url;
        resultBox.classList.remove('hidden');
      } catch (err) {
        alert('Network error.');
      }
    });
  
    copyBtn.addEventListener('click', async () => {
      const text = out.textContent;
      if (!text) return;
      try {
        await navigator.clipboard.writeText(text);
        copyBtn.textContent = 'Copied!';
        setTimeout(() => copyBtn.textContent = 'Copy', 1500);
      } catch {
        alert('Copy failed.');
      }
    });
  });
  