from pathlib import Path
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED
import hashlib
root=Path(__file__).resolve().parents[1]
dest=root/'dist'
dest.mkdir(exist_ok=True)
files=sorted((root/'AzeUI').rglob('*.lua'))+[root/'AzeUI/AzeUI.toc',root/'LICENSE']
zpath=dest/'AzeUI-0.3.0.zip'
with ZipFile(zpath,'w') as z:
    for p in files:
        assert p.is_file() and not p.is_symlink()
        name='AzeUI/LICENSE' if p.name=='LICENSE' else p.relative_to(root).as_posix()
        info=ZipInfo(name,(2027,1,1,0,0,0))
        info.create_system=3
        info.external_attr=0o100644<<16
        z.writestr(info,p.read_bytes(),compress_type=ZIP_DEFLATED,compresslevel=9)
with ZipFile(zpath) as z:
    assert z.testzip() is None and len(z.namelist())==9
(dest/'SHA256SUMS').write_text(hashlib.sha256(zpath.read_bytes()).hexdigest()+'  '+zpath.name+'\n',encoding='ascii',newline='\n')
print('PASS',zpath.name)
