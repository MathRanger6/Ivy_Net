exec(open("base.py").read())
P=list(body)
assert txt(P[217]).startswith('Generating artificial') and txt(P[290]).startswith('What the completed') and 'MOD-10' in txt(P[289])
def modify(i,s,keep=0):
 p=P[i]; children=[x for x in p if x.tag!=w('pPr')]
 group=rev('del')
 p.append(group)
 for x in children[keep:]:
  assert E.QName(x).localname in ['oMath','r']
  group.append(x)
  for t in x.iter(w('t')):t.tag=w('delText')
  for t in x.iter(w('instrText')):t.tag=w('delInstrText')
 ins=rev('ins');p.append(ins)
 for part in re.split(r'(\{[^}]+\})',s):
  if not part:continue
  if part.startswith('{'):
   idx,which=map(int,part[1:-1].split(','))
   original=E.fromstring(ZipFile(doc).read('word/document.xml')).find(w('body'))[idx]
   ins.append(deepcopy(xp(original,'m:oMath')[which]))
  else:
   t=E.SubElement(E.SubElement(ins,w('r')),w('t'));t.text=part;t.set('{http://www.w3.org/XML/1998/namespace}space','preserve')
def drop(i):
 el=P[i]
 if el.tag==w('p'):
  markpara(el,'del');delete_runs(el)
 else:
  assert el.tag==w('tbl')
  for row in el.findall(w('tr')):
   prop(row,'trPr').append(rev('del'))
   for p in xp(row,'.//w:p'):delete_runs(p)
modify(218,'The replay in Section 4.5 kept each player on his observed team. What would happen if the same players had different teammates? To answer that question, we keep each player’s measured performance and the size of every team fixed. We then vary how strongly the assignment process favors placing similar performers together.')
modify(221,'We use the observed team sizes to determine how many roster places each team has to fill. Every player gets exactly one of those places. Advancement is a separate decision. Once the teams are complete, players across all teams compete for the same K advancement places.')
modify(225,'We use the fixed-capacity version of the Levine–Gates assignment model. Chapter 5 develops the mathematics of group formation. Here we follow six players through one assignment to see how a change in teammates can arise even when no player’s performance changes.')
modify(227,'We draw the players in random order. As each player arrives, we compare his performance with the current mean performance of each team that still has room. We call that mean the team’s centroid. An empty team starts with the population mean as a reference. The first player’s performance replaces that reference, and each subsequent arrival updates the mean of the players on the team.')
modify(228,'The assignment preference {240,0} determines how much similarity matters. When {258,0}, each unfilled roster place has the same chance of receiving the next player. A team with two openings is then twice as likely to receive him as a team with one. As {240,0} increases, the draw gives more weight to openings on teams whose centroids are closer to the arriving player’s performance.')
modify(255,'Figure 4-6 shows one random assignment. Each row gives the probabilities before the draw and shows the teams after the draw.')
insertpara(P[258],'At step 3, both groups have two openings. Group 1 has a mean of −0.3 and Group 2 a mean of +0.3. Player P6, with a performance of +1.5, is closer to Group 2. With the assignment preference set to 2, his chance of joining Group 2 is 76.9%. He joins that group, raising its mean to +0.9.',P[227])
modify(258,'The next player, P5, now encounters a group whose mean exactly matches his own performance of +0.9. He joins Group 2 and fills its last place. By step 5, only Group 1 has openings, so both remaining players must join it. An early draw can thus change both the teammates a later player encounters and the choices still available to him.')
modify(260,'We choose the strength of the preference for similar teammates, {260,0}, before the first draw. We can measure how much sorting actually occurred only after the last player joins a team.')
modify(264,'In Figure 4-6, the two teams finish with means of −0.9 and +0.9. Differences between the team means account for about 77% of the total variation in performance. Imagine exchanging P1 and P6, the lowest and highest scorers. The team means would then be +0.1 and −0.1, and the share of variation between teams would fall to about 1%. Only the teammates would change. Each player would retain his original performance value.')
modify(280,'Even when {258,0}, team means can differ by chance. A useful reference is the average amount of sorting we would expect if we repeatedly assigned the same players at random to teams of these sizes. Appendix 4A.6 derives that expectation.')
modify(285,'Section 4.7 uses these artificial teams to ask two questions. First, can roster pressure change who advances even when the assignment rule gives no preference to similar teammates? We first assign players at random and select the highest performers. We then apply the roster penalty to those same players on those same teams and select the same number of winners by adjusted score. Counting the places that change hands tells us how much the penalty mattered on that assignment.')
modify(287,'Second, does it matter how the teams formed? We repeat the assignment with a different preference for similar teammates, using the same players, team sizes, arrival order and random draws. We recalculate pressure on the new teams and compare the winners under the same scoring rule and the same number of advancement places.')
modify(288,'We repeat this second comparison at different levels of scarcity. The contender threshold stays at the season’s 99th performance percentile as the number of advancement places changes. We report both how many places change hands and what fraction of the available places they represent. When places are scarce, even a small number of replacements can account for a substantial share of the winners.')
for i in [219,222,223,224,*range(229,255),261,263,*range(265,280),281,282,283,286,289]:drop(i)
assert txt(P[255]).startswith('Figure 4-6 shows')
pr=P[257].find(w('pPr'))
oldpr=deepcopy(pr)
pr.insert(1,E.Element(w('keepLines')))
change=rev('pPrChange');change.append(oldpr);pr.append(change)
assert sum('MOD-10' in txt(e) for e in body)==0
def xml(e):return E.tostring(e,encoding='UTF-8',xml_declaration=True,standalone=True)
with ZipFile(doc) as src,ZipFile('ready.docx','w') as out:
 old=E.fromstring(src.read('word/document.xml'));ob=old.find(w('body'))
 for k in ['ins','del','moveFrom','moveTo','bookmarkStart','bookmarkEnd','commentRangeStart','commentRangeEnd','commentReference']:
  assert not(Counter(xp(old,'//w:'+k+'/@w:id'))-Counter(xp(d,'//w:'+k+'/@w:id')))
 assert all(xml(e)==xml(ob[i]) for i,e in enumerate(P) if not 218<=i<=289 or i==256)
 assert all(xml(x)==xml(y) for x,y in zip(P[257][1:],ob[257][1:]))
 assert E.fromstring(src.read('word/settings.xml')).find(w('trackRevisions')) is not None
 for obj in src.infolist():out.writestr(deepcopy(obj),xml(d) if obj.filename=='word/document.xml' else src.read(obj.filename))
 print('new ins/del',[(k,len(xp(d,'//w:'+k))-len(xp(old,'//w:'+k))) for k in ['ins','del']])
for i in range(217,290):
 a=''.join(xp(P[i],'.//*[self::w:t or self::m:t][not(ancestor::w:del or ancestor::w:moveFrom)]/text()'))
 if a:print(i,a)
