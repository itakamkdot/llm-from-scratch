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
    if (!/^lesson_(02_tokenizer|39_bpe)\.py$/.test(data.filename)) throw Error('This file is not runnable in this browser.');
    py.FS.writeFile('/'+data.filename,data.code);
    await py.runPythonAsync('import runpy\nrunpy.run_path('+JSON.stringify('/'+data.filename)+', run_name="__main__")');
    self.postMessage({type:'done', code:0});
  } catch (error) {
    self.postMessage({type:'error', value:String(error)});
  }
};
