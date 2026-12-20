import os,re
i,o=map(os.getenv,["MAKEFUN_INPUT_DIR","MAKEFUN_OUTPUT_DIR"]);n,=os.listdir(i)
print(sum(map(int,re.findall(rb"took=(\d+)ms",open(i+"/"+n,"rb").read()))),file=open(o+"/"+n[:-2]+"out","w"))
