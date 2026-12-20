import re,glob,os
e=os.environ
d=e.get('MAKEFUN_INPUT_DIR','/input')
f=glob.glob(d+'/*.in')[0]
s=sum(map(int,re.findall(r'took=(\d{1,30})ms',open(f).read())))
open(e.get('MAKEFUN_OUTPUT_DIR','/output')+'/'+f.replace('\\','/').rsplit('/',1)[1][:-3]+'.out','w').write(str(s))
