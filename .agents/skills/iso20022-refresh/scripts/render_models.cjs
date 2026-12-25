// Render local Mermaid only. Bind the report to both input and SVG bytes.
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const {chromium} = require('playwright');
const sha = data => crypto.createHash('sha256').update(data).digest('hex');
async function render(input, output, bundle, browserPath) {
  fs.mkdirSync(output, {recursive:true});
  const browser = await chromium.launch({executablePath:browserPath, headless:true});
  try {
    const page = await browser.newPage();
    await page.route('**/*', route => route.abort());
    await page.addScriptTag({path:bundle});
    await page.evaluate(() => mermaid.initialize({startOnLoad:false, securityLevel:'strict',
      class:{useMaxWidth:false}, theme:'neutral'}));
    const report = {bundle_sha256:sha(fs.readFileSync(bundle)), browser:browser.version(), rendered:{}};
    for (const file of fs.readdirSync(input).filter(x=>x.endsWith('.mmd')).sort()) {
      const text = fs.readFileSync(path.join(input,file),'utf8');
      if (sha(text)+'.mmd' !== file) throw new Error('unexpected input digest '+file);
      const result = await page.evaluate(async code => {
        const {svg} = await mermaid.render('figure',code);
        document.body.innerHTML=svg;
        const el=document.querySelector('svg');
        const nodes=el.querySelectorAll('g.node').length;
        const edges=el.querySelectorAll('path.relation, path.flowchart-link').length;
        if(!nodes || !el.getBoundingClientRect().width || el.querySelector('.error-icon')) throw Error('Empty or invalid SVG');
        return {svg, nodes, edges};
      },text);
      const {svg, nodes, edges} = result;
      if (nodes !== (text.match(/^class C\d+\[/gm)||[]).length ||
          edges !== (text.match(/^C\d+ .*--/gm)||[]).length) {
        throw new Error('SVG node/edge mismatch '+file+' '+nodes+' '+edges);
      }
      fs.writeFileSync(path.join(output,sha(text)+'.svg'),svg);
      if (process.env.MODEL_PREVIEWS) {
        await page.evaluate(() => {
          const svg = document.querySelector('svg');
          const {width, height} = svg.getBoundingClientRect();
          const scale = Math.min(1, 1800/width, 1350/height);
          svg.setAttribute('width', width*scale);
          svg.setAttribute('height', height*scale);
        });
        await page.locator('svg').first().screenshot({path:path.join(output,sha(text)+'.png')});
      }
      report.rendered[sha(text)] = {nodes, edges, svg_sha256:sha(svg)};
    }
    fs.writeFileSync(path.join(output,'report.json'),JSON.stringify(report,null,2)+'\n');
    console.log(Object.keys(report.rendered).length+' unique diagrams rendered');
  } finally { await browser.close(); }
}
render(...process.argv.slice(2)).catch(e=>{console.error(e);process.exitCode=1;});
