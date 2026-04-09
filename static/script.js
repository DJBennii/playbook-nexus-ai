const generateBtn = document.getElementById('generateBtn');
const executeBtn = document.getElementById('executeBtn');
const promptInput = document.getElementById('prompt');
const workspace = document.getElementById('workspace');
const playbookCode = document.getElementById('playbookCode');
const explanationText = document.getElementById('explanationText');
const terminalOutput = document.getElementById('terminalOutput');
const genLoader = document.getElementById('genLoader');
const execLoader = document.getElementById('execLoader');

let currentPlaybook = '';

generateBtn.addEventListener('click', async () => {
  const prompt = promptInput.value.trim();
  if (!prompt) return;

  // UI State
  generateBtn.disabled = true;
  genLoader.style.display = 'inline-block';
  workspace.classList.remove('hidden');
  playbookCode.textContent = 'Generating...';
  explanationText.innerHTML = '';
  terminalOutput.textContent = 'Waiting for execution...';
  executeBtn.disabled = true;

  try {
    const res = await fetch('/api/generate', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ prompt })
    });

    const data = await res.json();
    
    if (data.playbook_yaml) {
      currentPlaybook = data.playbook_yaml;
      playbookCode.textContent = currentPlaybook;
      
      // Extract explanation (everything that isn't the YAML code block)
      let expl = data.full_response.replace(/```yaml([\s\S]*?)```/g, '').trim();
      if (!expl) expl = "Playbook generated successfully.";
      
      // Basic markdown styling for explanations
      explanationText.innerHTML = expl.replace(/\n/g, '<br>');
      executeBtn.disabled = false;
    } else {
      playbookCode.textContent = 'Error: No YAML returned.';
      explanationText.textContent = data.full_response || 'An error occurred during generation.';
    }

  } catch (err) {
    playbookCode.textContent = `Error: ${err.message}`;
  } finally {
    generateBtn.disabled = false;
    genLoader.style.display = 'none';
  }
});

executeBtn.addEventListener('click', async () => {
  if (!currentPlaybook) return;

  // UI State
  executeBtn.disabled = true;
  execLoader.style.display = 'inline-block';
  terminalOutput.textContent = 'Running playbook...';

  try {
    const res = await fetch('/api/execute', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ playbook_yaml: currentPlaybook })
    });

    const data = await res.json();
    terminalOutput.textContent = data.output;
    
    if (data.status === 'success') {
      terminalOutput.style.color = '#10b981'; // accent green
    } else {
      terminalOutput.style.color = '#ef4444'; // red error
    }
  } catch (err) {
    terminalOutput.textContent = `Execution Error: ${err.message}`;
    terminalOutput.style.color = '#ef4444';
  } finally {
    executeBtn.disabled = false;
    execLoader.style.display = 'none';
  }
});
