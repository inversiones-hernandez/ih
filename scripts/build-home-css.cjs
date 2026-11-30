// Ejecutar con clean-css disponible en NODE_PATH. Conserva styles.css y portada.css como fuentes editables.
const fs=require('node:fs');
const CleanCSS=require('clean-css');
const source=['styles.css','portada.css'].map(p=>fs.readFileSync(p,'utf8')).join('\n');
const output=new CleanCSS({level:1,rebase:false}).minify(source);
if(output.errors.length)throw Error(output.errors.join('\n'));
fs.writeFileSync('home.min.css',output.styles+'\n');
console.log(JSON.stringify({original:source.length,minified:output.styles.length,warnings:output.warnings}));
