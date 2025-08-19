import React, { useState } from 'react';
import MonacoEditor from 'react-monaco-editor';
import axios from 'axios';

const Editor = () => {
  const [language, setLanguage] = useState('python');
  const [code, setCode] = useState('');
  const [output, setOutput] = useState('');

  const runCode = async () => {
    try {
      const response = await axios.post('http://localhost:5000/execute', {
        language,
        code,
      });
      setOutput(response.data.output);
    } catch (error) {
      setOutput(error.message);
    }
  };

  return (
    <div>
      <select value={language} onChange={(e) => setLanguage(e.target.value)}>
        <option value="python">Python</option>
        <option value="java">Java</option>
      </select>

      <MonacoEditor
        height="400"
        language={language}
        theme="vs-dark"
        value={code}
        onChange={setCode}
      />

      <button onClick={runCode}>Run</button>

      <h3>Output:</h3>
      <pre>{output}</pre>
    </div>
  );
};

export default Editor;
