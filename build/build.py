"""Builds index.html (Schedule) and history.html (History) from build/src.html.
Usage: python3 build/build.py [private_output_dir]
Sections are marked <!--@sched-->, <!--@hist--> and <!--@private--> in src.html."""
import re,sys,os
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src=open(os.path.join(root,'build','src.html')).read()
def strip(s,tag): return re.sub(r'<!--@%s-->.*?<!--/@%s-->'%(tag,tag),'',s,flags=re.S)
def keep(s,tag): return s.replace('<!--@%s-->'%tag,'').replace('<!--/@%s-->'%tag,'')
targets=[('public',root)]+([('private',sys.argv[1])] if len(sys.argv)>1 else [])
for variant,outdir in targets:
    for page,fn in [('sched','index.html'),('hist','history.html')]:
        s=keep(strip(src,'hist' if page=='sched' else 'sched'),page)
        s=keep(s,'private') if variant=='private' else strip(s,'private')
        s=s.replace('@PAGE',page).replace('@CUR_SCHED','aria-current="page"' if page=='sched' else '').replace('@CUR_HIST','aria-current="page"' if page=='hist' else '')
        s=s.replace('<title>Training Diary · Jake Arkwright</title>','<title>%s · Training Diary · Jake Arkwright</title>'%('Schedule' if page=='sched' else 'History'))
        assert '<!--@' not in s
        open(os.path.join(outdir,fn),'w').write(s)
        print(variant,fn)
