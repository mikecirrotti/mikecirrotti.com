// Guard unpublished routes and metadata in the actual emitted build.
import { readFile, access } from 'node:fs/promises';
import { join } from 'node:path';
import { harnessPreviewEnabled } from '../src/lib/harness-preview.mjs';
const root=process.argv[2] ?? 'dist';
const preview=harnessPreviewEnabled();
const prefix='work/the-horse-and-the-harness';
const exists=async path=>{try{await access(path);return true;}catch{return false;}};
const routes=['','overview','made-once','machinery','every-episode','diagram'];
for(const route of routes){
 const path=join(root,prefix,route,'index.html');
 if(await exists(path)){
  if(!preview)throw new Error('Unpublished route in production output: '+route);
  const html=await readFile(path,'utf8');
  if(!html.includes('name="robots" content="noindex"'))throw new Error('Draft lacks noindex.');
  if(html.includes('rel="canonical"'))throw new Error('Draft claims a canonical publication URL.');
 }else if(preview)throw new Error('Missing draft page: '+route);
}
for(const file of ['index.html','work/index.html','llms.txt','resume.json','sitemap-0.xml']){
 const path=join(root,file);
 if(await exists(path) && (await readFile(path,'utf8')).includes('/'+prefix+'/')){
  throw new Error('Unpublished draft linked from '+file);
 }
}
if(await exists(join(root,prefix,'introduction','index.html')))throw new Error('Legacy introduction must redirect, not duplicate the landing page.');
const redirects=await exists(join(root,'_redirects')) ? await readFile(join(root,'_redirects'),'utf8') : '';
if(preview && !redirects.includes('/'+prefix+'/introduction/ /'+prefix+'/ 301'))throw new Error('Missing legacy introduction redirect.');
if(!preview && redirects.includes('/'+prefix+'/'))throw new Error('Draft redirect leaked into production.');
console.log(preview?'Draft routes and metadata verified; public indexes omit them.':'Production output excludes unpublished draft routes and index references.');
