import re,glob,os
e=os.environ
f=glob.glob(e.get('MAKEFUN_INPUT_DIR','/input')+'/*.in')[0]
open(e.get('MAKEFUN_OUTPUT_DIR','/output')+'/'+os.path.basename(f)[:-3]+'.out','w').write(str(sum(map(int,re.findall(r'took=(\d{1,30})ms',open(f).read())))))
