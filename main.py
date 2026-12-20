import re,glob,os
e=os.environ
i=glob.glob(e.get('MAKEFUN_INPUT_DIR','/input')+'/*.in')[0]
n=i.replace('\\','/').rsplit('/',1)[1][:-3]
s=sum(map(int,re.findall(r'took=(\d{1,30})ms',open(i).read())))
open(e.get('MAKEFUN_OUTPUT_DIR','/output')+'/'+n+'.out','w').write(str(s))
