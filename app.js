const phoneInput = document.getElementById('phone-number');
const callButton = document.getElementById('call-button');
const status = document.getElementById('status');
const signal = document.getElementById('signal');

function renderStatus(message, variant = 'idle') {
  status.textContent = message;
  status.className = `status ${variant}`;
  signal.style.opacity = variant === 'connecting' ? '1' : '0.4';
}

callButton.addEventListener('click', async () => {
  const phone = phoneInput.value.trim();
  if (!phone) {
    renderStatus('Please enter a phone number.', 'error');
    return;
  }

  renderStatus('Connecting your call...', 'connecting');

  try {
    const response = await fetch('/trigger_call', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ phone_number: phone }),
    });
    const data = await response.json();

    if (!response.ok || !data.ok) {
      renderStatus(data.message || 'Call failed.', 'error');
      return;
    }

    renderStatus(data.simulated ? 'Simulated call started.' : 'Call request submitted.', 'idle');
  } catch (error) {
    renderStatus('Unable to reach the call service.', 'error');
  }
});
