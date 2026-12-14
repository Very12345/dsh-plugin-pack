import {extractTarGz} from './tar-extract.mjs'
import {parsePluginList} from './plugin-list.mjs'
import {readFileSync, readdirSync, mkdirSync} from 'node:fs'
import assert from 'node:assert/strict'
const read = p=>readFileSync(p,'utf8')
const cfg = JSON.parse(read('pack.json'))
for(const file of readdirSync('dist')){
  const key=file.split('.')[0]
  if(file.endsWith('.tgz')){
    const dest='check/'+key
    mkdirSync(dest,{recursive:true})
    await extractTarGz('dist/'+file,dest)
    const manifest=JSON.parse(read(dest+'/dsh-quick-setup-pack.json'))
    assert.deepEqual(manifest.plugins.map(p=>p.name), cfg.plugins.filter(p=>p.repo.startsWith("Very12345/")).map(p=>p.name))
    for(const p of manifest.plugins){
      const pkg=JSON.parse(read(dest+'/'+p.dir+'/package.json'))
      assert.equal(pkg.name,p.name)
      assert.equal(pkg.version,p.version)
    }
    console.log(file,manifest.plugins.length)
  }else if(file.endsWith('.txt')){
    const list=parsePluginList(read('dist/'+file))
    assert.deepEqual(list.warnings,[])
    assert.deepEqual(list.entries.map(p=>p.name+'@'+p.version),cfg.plugins.filter(p=>!p.sha).map(p=>p.spec))
    console.log(file,list.entries.length)
  }
}
