import re,os
A=os.environ.get('MAKEFUN_INPUT_DIR','/input')
n=os.listdir(A)[0]
O=A.replace('input','output')
open(O+'/'+n[:-3]+'.out','w').write(str(sum(int(v)for v in re.findall(r'took=(\d{1,30})ms',open(A+'/'+n).read()))))
