exec(open('base.py').read())
for i in (217,220,222,227,256,257,263,289):
 print(i,re.sub(' xmlns:[^=]+="[^"]+"','',E.tostring(body[i],encoding='unicode'))[:1600])
print('tracking',E.fromstring(ZipFile(doc).read('word/settings.xml')).find(w('trackRevisions')))
