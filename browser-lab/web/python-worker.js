const PYTHON_CDN = 'https://cdn.jsdelivr.net/pyodide/v0.27.7/full/';
let py;
self.onmessage = async ({ data }) => {
  try {
    if (!py) {
      importScripts(PYTHON_CDN + 'pyodide.js');
      py = await self.loadPyodide({indexURL: PYTHON_CDN});
    }
    self.postMessage({type:'ready'});
    py.setStdout({batched: value => self.postMessage({type:'output', value: value + '\n'})});
    py.setStderr({batched: value => self.postMessage({type:'output', value: value + '\n'})});
    await py.runPythonAsync(data.code);
    self.postMessage({type:'done', code:0});
  } catch (error) {
    self.postMessage({type:'error', value:String(error)});
  }
};
