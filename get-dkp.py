import urllib.request,json,tarfile,os,pathlib
root=pathlib.Path('dkp-root').resolve();root.mkdir(exist_ok=True)
repo='devkitpro/devkita64'
ua={'User-Agent':'devkitPro OCI toolchain fetch'}
with urllib.request.urlopen('https://auth.docker.io/token?service=registry.docker.io&scope=repository:'+repo+':pull') as r: token=json.load(r)['token']
headers={**ua,'Authorization':'Bearer '+token,'Accept':'application/vnd.oci.image.manifest.v1+json, application/vnd.docker.distribution.manifest.v2+json'}
base='https://registry-1.docker.io/v2/'+repo
manifest='sha256:82575ea78651b530b2e232bb3799cfd1fe331514e053d5f724bb4b28191fb79d'
with urllib.request.urlopen(urllib.request.Request(base+'/manifests/'+manifest,headers=headers)) as r: m=json.load(r)
for i,layer in enumerate(m['layers']):
 print('FETCH',i,layer['digest'],layer['size'],flush=True)
 with urllib.request.urlopen(urllib.request.Request(base+'/blobs/'+layer['digest'],headers=headers),timeout=120) as r:
  with tarfile.open(fileobj=r,mode='r|*') as tar:
   for e in tar:
    if e.name.lstrip('./').startswith('opt/devkitpro/'):
     try:tar.extract(e,root,filter='data')
     except (tarfile.FilterError, OSError, KeyError) as ex: print('skip',e.name,str(ex),flush=True)
print('DONE',flush=True)
