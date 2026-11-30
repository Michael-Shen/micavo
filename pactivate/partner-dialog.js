for (const trigger of document.querySelectorAll('[data-partner-dialog]')) {
  const dialog = document.getElementById(trigger.dataset.partnerDialog);
  trigger.addEventListener('click', () => dialog.showModal());
  dialog.addEventListener('close', () => trigger.focus());
}
