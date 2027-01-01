cd $(dirname $0); { ../vid/venv/bin/python - <<'P'
import re
s=open('../ep2/page.html').read();i=s.rindex('</script>');s=s[:i]
a=s.index('const TL=');b=s.index('const W=1920',a)
s=s[:a]+'const TL='+open('tl.json').read()+';\n'+s[b:]
import glob
x='\n'.join(open(f).read() for f in ['p3.js','hands.js','e4.js','c3.js']+sorted(glob.glob('s_*.js')))
open('page.html','w').write(s+x+'</script>')
P
}
