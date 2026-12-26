#!/usr/bin/env python3
"""Build from YOUR own validated USA Kirby Air Ride DOL. No data downloads."""
from pathlib import Path
import argparse, concurrent.futures, hashlib, os, shutil, subprocess, sys
p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('--root',type=Path,default=Path(__file__).resolve().parent);p.add_argument('--jobs',type=int,default=6);p.add_argument('--out',type=Path,default=Path('output'));args=p.parse_args()
root=args.root.resolve(); src=root/'dragoon'; rt=src/'gcn-recomp/runtime'; dk=Path(os.environ.get('DEVKITPRO',root/'dkp-root/opt/devkitpro')); cc=dk/'devkitA64/bin/aarch64-none-elf-gcc'; cxx=dk/'devkitA64/bin/aarch64-none-elf-g++'; out=args.out.resolve();out.mkdir(parents=True,exist_ok=True)
os.environ['DEVKITPRO']=str(dk.resolve());os.environ['DEVKITA64']=str((dk/'devkitA64').resolve())
work=out/'private';work.mkdir(exist_ok=True);dol=work/'main.dol'
def run(*c): subprocess.run([str(x) for x in c],check=True)
expected='977533bb96e6a16e127946396489be1b4164ac42'
if args.input.suffix.lower()=='.dol':
 if hashlib.sha1(args.input.read_bytes()).hexdigest()!=expected: sys.exit('Only your USA GKYE01 DOL (original SHA1) is supported.')
 if args.input.resolve()!=dol: shutil.copyfile(args.input,dol)
else:run(sys.executable,src/'gcn-recomp/recomp/extract_dol.py',args.input,dol,'GKYE01',expected)
if hashlib.sha1(dol.read_bytes()).hexdigest()!=expected: sys.exit('Incorrect main.dol SHA-1.')
cache=root/'runtime-objects'; lib=root/'sdl-prefix/lib/libSDL3.a'
if not lib.is_file(): sys.exit('Missing runtime kit. Download the v0.1.2 build-kit release or run bash build_runtime.sh.')
objects=sorted(cache.rglob('*.o'))
if len(objects)!=96: sys.exit(f'Incomplete runtime cache: {len(objects)} of 96 objects. Run bash build_runtime.sh.')
gen=work/'gen';gen.mkdir(exist_ok=True);run(sys.executable,src/'gcn-recomp/recomp/recomp.py',dol,src/'analysis/symbols.txt',gen,src/'recomp')
obj=work/'obj';obj.mkdir(exist_ok=True)
common=['-march=armv8-a+crc+crypto','-mtune=cortex-a57','-mtp=soft','-ftls-model=local-exec','-ffunction-sections','-fdata-sections','-D__SWITCH__','-O2','-fPIC','-DNDEBUG','-ffp-contract=off','-fno-strict-aliasing','-std=gnu11','-Wno-unused-label','-Wno-unused-variable','-I'+str(rt),'-I'+str(gen)]
def compile_one(f):
 dest=obj/(f.stem+'.o');run(cc,*common,'-c',f,'-o',dest);return dest
sources=sorted(gen.glob('*.c')); print('Compiling',len(sources),'translation units',flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=max(1,args.jobs)) as pool: generated=list(pool.map(compile_one,sources))
elf=work/'KirbyAirRide.elf';run(cxx,'-march=armv8-a+crc+crypto','-mtune=cortex-a57','-mtp=soft','-fPIE','-specs='+str(dk/'libnx/switch.specs'),'-L'+str(dk/'libnx/lib'),'-L'+str(dk/'portlibs/switch/lib'),'-Wl,--gc-sections','-Wl,--wrap=pthread_create','-o',elf,*objects,*generated,'-Wl,--start-group',lib,'-lEGL','-lglapi','-ldrm_nouveau','-lnx','-lm','-lstdc++','-lpthread','-Wl,--end-group')
sd=out/'switch/KirbyAirRide'; (sd/'rom').mkdir(parents=True,exist_ok=True);nro=sd/'KirbyAirRide.nro';nacp=work/'KirbyAirRide.nacp';run(dk/'tools/bin/nacptool','--create','Kirby Air Ride NX','Dragoon contributors / NX port','0.1.2',nacp);run(dk/'tools/bin/elf2nro',elf,nro,'--icon='+str(root/'icon.jpg'),'--nacp='+str(nacp)); assert nro.read_bytes()[16:20]==b'NRO0';shutil.copyfile(root/'MAKE_NSP.cmd',out/'MAKE_NSP.cmd');print('NRO',nro,hashlib.sha256(nro.read_bytes()).hexdigest(),flush=True)
